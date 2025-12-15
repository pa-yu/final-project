import datetime
from django.urls import reverse
from tracker.models import Application, Company

def test_create_application_post(client, db):
    url = reverse("tracker:application_create")
    resp = client.post(url, data={
        "company_name": "Beta Inc",
        "title": "Data Analyst",
        "date_applied": datetime.date.today().isoformat(),
        "status": "APPLIED",
        "notes": "test",
    })
    assert resp.status_code in (302, 303)
    assert Company.objects.filter(name="Beta Inc").exists()
    assert Application.objects.count() == 1
