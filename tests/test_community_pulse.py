import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "community-manager-agent" / "scripts" / "community_pulse.py"


def run(text, *args, raw=None):
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp) / "log.csv"
        p.write_bytes(raw if raw is not None else text.encode("utf-8"))
        r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(p), "--host", "mira", *args], capture_output=True,
                           text=True, timeout=60)
    assert "Traceback" not in r.stderr, r.stderr
    return r


HEAD = "when,member,thread\n"


def test_bad_logs_stop_with_a_message():
    for text, word in (("", "missing column"), (HEAD, "no posts"), ("when,member\n2027-01-04,a\n", "thread"),
                       (HEAD + "4 January,a,t\n", "line 2"), (HEAD + "2027-01-04,,t\n", "line 2")):
        r = run(text)
        assert r.returncode == 2 and word in r.stderr, (text, r.stderr)
    assert run("", raw=b"\xff\xfe\x00a").returncode == 2


def test_one_row_and_no_early_verdict():
    r = run(HEAD + "2027-01-04T09:00,Mira,hello\n")
    assert r.returncode == 0 and "Decide after week 6" in r.stdout and "(1 day(s) only)" in r.stdout


def test_comma_quote_and_amount_in_a_thread_name():
    r = run(HEAD + '2027-01-04T09:00,a,"Is 1,234.50 ""fair""?"\n2027-01-07T09:00,mira,other\n')
    assert 'still no answer: Is 1,234.50 "fair"?' in r.stdout


def test_answer_after_24_hours_is_late_but_answered():
    r = run(HEAD + "2027-01-04T09:00,a,q\n2027-01-05T10:00,mira,q\n2027-01-08T10:00,b,x\n", "--today", "2027-01-10")
    assert r.stdout.splitlines()[1].split()[-1] == "1" or "1" in r.stdout.splitlines()[1]
    assert "still no answer: q" not in r.stdout


def test_dates_only_give_the_next_day_the_benefit_of_the_doubt():
    r = run(HEAD + "2027-01-04,a,q\n2027-01-05,mira,q\n", "--today", "2027-01-10")
    assert r.stdout.splitlines()[1].rstrip().endswith("0")


def test_zone_times_and_mixed_forms_sort():
    r = run(HEAD + "2027-01-04T23:30:00Z,a,q\n2027-01-05T01:00:00+01:00,b,q\n2027-01-04,mira,z\n")
    assert r.returncode == 0 and r.stdout.splitlines()[1].split()[4] == "2"


def test_stop_rule_and_newsletter_rule():
    quiet = (ROOT / "examples" / "quiet.csv").read_text(encoding="utf-8")
    r = run(quiet, "--today", "2027-02-14")
    assert r.returncode == 1 and "STOP RULE MET" in r.stdout
    rows = [HEAD]
    for week in range(6):
        d = 4 + 7 * week
        day = f"2027-01-{d:02d}" if d <= 31 else f"2027-02-{d - 31:02d}"
        rows += [f"{day}T09:00,mira,w{week}\n"] + [f"{day}T1{i}:00,p{i},w{week}\n" for i in range(5)]
    r = run("".join(rows), "--today", "2027-02-14")
    assert r.returncode == 1 and "NO MEMBER ANSWERED" in r.stdout


def test_names_are_never_printed_and_the_shown_run_is_real():
    log = (ROOT / "examples" / "log.csv").read_text(encoding="utf-8")
    r = run(log, "--today", "2027-02-14")
    assert "m07" not in r.stdout and "1 member(s) asked something" in r.stdout
    for f in ("README.md", "skills/community-manager-agent/references/worked-example.md"):
        assert r.stdout.strip() in (ROOT / f).read_text(encoding="utf-8"), f


def test_a_wrong_host_name_is_noticed():
    r = run(HEAD + "2027-01-04T09:00,a,q\n")
    assert "Check the name after --host" in r.stdout


def two_hosts(text, hosts):
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp) / "log.csv"
        p.write_text(HEAD + text, encoding="utf-8")
        return subprocess.run([sys.executable, "-I", str(SCRIPT), str(p), "--host", hosts], capture_output=True, text=True, timeout=60).stdout


def test_a_host_who_answers_another_host_is_no_answer():
    log = "2027-01-04T09:00,mira,hello\n2027-01-04T10:00,jonas,hello\n2027-01-08T10:00,a,other\n"
    out = two_hosts(log, "mira,jonas")
    assert "still no answer: hello (your post)" in out and out.splitlines()[1].split("(")[0].split()[-1] == "1", out
    out = two_hosts(log + "2027-01-04T11:00,b,hello\n", "mira,jonas")
    assert "still no answer: hello" not in out, out


def test_one_wrong_name_of_two_is_noticed():
    log = "2027-01-04T09:00,mira,hello\n2027-01-04T10:00,jonas,hello\n"
    assert "note: no post by jonass in this log. Check the name after --host." in two_hosts(log, "mira,jonass")
    assert "note" not in two_hosts(log, "Mira, jonas")
