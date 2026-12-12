"""Where a saved case came from: labelled once, never deleted, shown and filtered on /cases."""
import sqlite3

import database


def test_classify_rules():
    assert database.classify({"rate": 833, "advance": 3000, "outstanding": 5498, "created_at": "2026-12-01T10:00:00+00:00"}) == "demo"
    assert database.classify({"rate": 5000, "advance": 3000, "outstanding": 5500, "created_at": "2026-12-13T10:00:00+00:00"}) == "demo"
    assert database.classify({"rate": 700, "advance": 0, "outstanding": 4200, "created_at": "2026-12-05T06:00:00+00:00"}) == "field_test"
    # 4 Dec 20:00 UTC is 5 Dec 01:30 in India: a field-test day
    assert database.classify({"rate": 700, "advance": 0, "outstanding": 4200, "created_at": "2026-12-04T20:00:00+00:00"}) == "field_test"
    assert database.classify({"rate": 700, "advance": 0, "outstanding": 4200, "created_at": "2026-12-10T06:00:00+00:00"}) == "test"
    assert database.classify({"created_at": "garbage"}) == "test"


def test_migration_labels_every_row_and_deletes_none(tmp_path, monkeypatch):
    path = tmp_path / "old.db"
    conn = sqlite3.connect(path)
    conn.execute(database.SCHEMA)
    rows = [("s1", 6, 833, 3000, 0, 8498, 3000, 5498, "2026-12-11T10:00:00+00:00"),
            ("s2", 6, 700, 0, 0, 4200, 0, 4200, "2026-12-08T09:00:00+00:00"),
            ("s3", 2, 500, 0, 0, 1000, 0, 1000, "2026-12-12T09:00:00+00:00")]
    conn.executemany("INSERT INTO wage_cases (session_id, days, rate, advance, payments, expected, received, outstanding, created_at)"
                     " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", rows)
    conn.commit(); conn.close()
    monkeypatch.setattr(database, "DB_PATH", str(path))
    database.init_db()
    database.init_db()                              # a second start changes nothing
    got = dict(sqlite3.connect(path).execute("SELECT session_id, source FROM wage_cases").fetchall())
    assert got == {"s1": "demo", "s2": "field_test", "s3": "test"}


def test_cases_page_labels_and_filter(monkeypatch):
    import app as app_module
    from tests.test_actions import result_card, act
    import agent_llm
    monkeypatch.setattr(app_module, "env_key", lambda name: None)
    monkeypatch.setattr(agent_llm, "enabled", lambda: False)
    cl = app_module.app.test_client()
    sid, _ = result_card(cl)
    ref = act(cl, sid, ["save"])["reference_id"]
    assert database.get_case(sid)["source"] == "test"           # a real conversation, not the demo
    page = cl.get("/cases").get_data(as_text=True)
    assert 'class="source-label" data-source="test">टेस्ट<' in page and 'data-source-filter="demo"' in page
    assert ref in cl.get("/cases?source=test").get_data(as_text=True)
    assert ref not in cl.get("/cases?source=demo").get_data(as_text=True)
    assert ref in cl.get("/cases?source=test&stage=1").get_data(as_text=True)
    assert ref in cl.get("/cases?source=bogus").get_data(as_text=True)   # an unknown value shows all
    body = cl.get(f"/case/{ref}").get_data(as_text=True)
    assert 'id="case-source" data-source="test">टेस्ट<' in body
