"""Real application turn and state restore behind the front door; scripted model transport."""

import json

from front_door_host import MERCHANT, FrontDoorHost
from server import App, Budget
from test_submission_host import MESSAGE, MerchantEndpoint
from workflow import conversation, synthetic_submission


def test_moved_turn_resumes_after_restart_and_submits_once(tmp_path):
    endpoint = MerchantEndpoint(Budget(tmp_path / "usage.sqlite3"), ["approved"] * 6)
    synthetic = synthetic_submission(tmp_path / "company")

    def app():
        result = App(endpoint, synthetic=synthetic)
        original = result.new_session

        def new_session():
            session = original()
            endpoint.session = session
            return session

        result.new_session = new_session
        return result

    first_app = app()
    first = FrontDoorHost(first_app, tmp_path / "fd")
    first.menu("order")
    view = first.message(MESSAGE)
    topic = first.memory.active(MERCHANT)
    saved = json.loads(first.memory.order_state(topic.topic_id))
    order_id = saved["conversation"]["intake"]["state"]["id"]
    assert saved["conversation"]["intake"]["state"]["details"]["order_price"] == "12.30"
    assert first_app.sessions == {}
    second_app = app()
    second = FrontDoorHost(second_app, tmp_path / "fd")
    second.message("That is all, proceed.")
    view = second.message("Yes, I confirm.")
    assert view["current_topic"] is None
    assert second.memory.order_state(topic.topic_id) is None
    assert second_app.sessions == {}
    assert endpoint.session.id == order_id
    assert conversation(endpoint.session).submission_started
    assert any("SYNTHETIC COMPANY" in e["text"] for e in view["entries"])
