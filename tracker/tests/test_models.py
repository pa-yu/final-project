import datetime
from tracker.models import Company, Application

def test_create_application(db):
    c = Company.objects.create(name="Acme")
    app = Application.objects.create(
        company=c,
        title="Software Engineer",
        date_applied=datetime.date.today(),
        status=Application.Status.APPLIED,
    )
    assert str(app)
    assert app.company.name == "Acme"
