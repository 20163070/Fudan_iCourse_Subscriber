import unittest
from unittest.mock import Mock, call, patch

import main


class BatchDelivery(unittest.TestCase):
    @patch.object(main, "_check_session")
    @patch.object(main, "LectureRunner")
    def test_send_at_three_then_flush_tail(self, runner, session):
        db, mail, reporter = Mock(), Mock(), Mock()
        db.get_unsent_lectures.return_value = []
        runner.return_value.run.return_value = "notes"
        lectures = [("c", "demo", {"sub_id": str(i)}) for i in range(7)]
        items = []
        main._drive_lectures(Mock(), db, Mock(), Mock(), Mock(), reporter,
                             lectures, items, emailer=mail)
        self.assertEqual(mail.send.call_count, 2)
        self.assertEqual(len(items), 1)
        main._send_email(mail, db, reporter, items)
        self.assertEqual(db.mark_emailed_batch.call_args_list,
                         [call(["0", "1", "2"]), call(["3", "4", "5"]), call(["6"])])
        self.assertEqual(items, [])
