from locust import HttpUser, task, between

H = {"X-User-ID": "Mitch-6973", "X-Tenant-ID": "TAGAYTAY"}
PATH = "/api/v1/training/taxpayers"
NAME_ERR = "2-100 characters"
EMAIL_ERR = "invalid email format"
MOBILE_ERR = "must be a PH mobile"


class TaxpayerUser(HttpUser):
    wait_time = between(2, 6)

    def _list(self, name, user):
        with self.client.get(PATH, headers={**H, "X-User-ID": user}, name=name, catch_response=True) as r:
            if r.status_code != 200:
                r.failure(f"expected 200, got {r.status_code}")
            elif not isinstance(r.json(), list):
                r.failure("expected a JSON list")
            else:
                r.success()

    def _rejected(self, name, body, field, text):
        with self.client.post(PATH, headers=H, json=body, name=name, catch_response=True) as r:
            detail = (r.json() or {}).get("detail", {}) if r.status_code == 422 else {}
            if r.status_code != 422:
                r.failure(f"expected 422, got {r.status_code}")
            elif text not in str(detail.get(field, "")):
                r.failure(f"422 without the {field} message")
            else:
                r.success()

    @task
    def a5(self): self._list("A5 GET /taxpayers", "Mitch-6973")

    @task
    def a21(self): self._list("A21 GET /taxpayers (owner)", "Mitch-6973")

    @task
    def a22(self): self._list("A22 GET /taxpayers (other user)", "Mitch-6973-other")

    @task
    def a13(self): self._rejected("A13 POST /taxpayers 1-char name", {"full_name": "A", "mobile": "09170000001", "email": "a@example.com"}, "full_name", NAME_ERR)

    @task
    def a14(self): self._rejected("A14 POST /taxpayers 101-char name", {"full_name": "A" * 101, "mobile": "09170000001", "email": "a@example.com"}, "full_name", NAME_ERR)

    @task
    def a15(self): self._rejected("A15 POST /taxpayers name with @", {"full_name": "Ana @ Cruz", "mobile": "09170000001", "email": "a@example.com"}, "full_name", NAME_ERR)

    @task
    def a18(self): self._rejected("A18 POST /taxpayers email no @", {"full_name": "Ana Cruz", "mobile": "09170000001", "email": "a.example.com"}, "email", EMAIL_ERR)

    @task
    def a19(self): self._rejected("A19 POST /taxpayers email two @", {"full_name": "Ana Cruz", "mobile": "09170000001", "email": "a@@example.com"}, "email", EMAIL_ERR)

    @task
    def a25(self): self._rejected("A25 POST /taxpayers mobile 08", {"full_name": "Ana Cruz", "mobile": "08123456789", "email": "a@example.com"}, "mobile", MOBILE_ERR)

    @task
    def a26(self): self._rejected("A26 POST /taxpayers mobile 10 digits", {"full_name": "Ana Cruz", "mobile": "0912345678", "email": "a@example.com"}, "mobile", MOBILE_ERR)

    @task
    def a27(self): self._rejected("A27 POST /taxpayers mobile 12 digits", {"full_name": "Ana Cruz", "mobile": "091234567890", "email": "a@example.com"}, "mobile", MOBILE_ERR)
