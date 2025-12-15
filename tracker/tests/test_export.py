import datetime
from django.urls import reverse
from tracker.models import Company, Application

def test_export_xlsx(client, db):
    c = Company.objects.create(name="Gamma")
    Application.objects.create(
        company=c,
        title="PM",
        date_applied=datetime.date.today(),
        status="APPLIED",
        notes="hello",
    )

    resp = client.get(reverse("tracker:export_xlsx"))
    assert resp.status_code == 200
    assert "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" in resp["Content-Type"]
    assert len(resp.content) > 200
