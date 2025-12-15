import datetime

from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse

from .forms import ApplicationForm
from .models import Application, Company

from io import BytesIO
from openpyxl import Workbook



def application_list(request):
    qs = Application.objects.select_related("company").all()

    status = request.GET.get("status", "").strip()
    company = request.GET.get("company", "").strip()
    q = request.GET.get("q", "").strip()

    if status:
        qs = qs.filter(status=status)
    if company:
        qs = qs.filter(company__name__icontains=company)
    if q:
        qs = qs.filter(title__icontains=q)

    context = {
        "applications": qs,
        "status": status,
        "company": company,
        "q": q,
        "status_choices": Application.Status.choices,
    }
    return render(request, "tracker/application_list.html", context)


def application_create(request):
    if request.method == "POST":
        form = ApplicationForm(request.POST)
        if form.is_valid():
            company_name = form.cleaned_data["company_name"].strip()
            company, _ = Company.objects.get_or_create(name=company_name)

            app = form.save(commit=False)
            app.company = company
            app.save()

            return redirect("tracker:application_list")
    else:
        form = ApplicationForm()

    return render(request, "tracker/application_form.html", {"form": form, "mode": "Create"})


def application_edit(request, pk: int):
    app = get_object_or_404(Application, pk=pk)

    if request.method == "POST":
        form = ApplicationForm(request.POST, instance=app)
        if form.is_valid():
            company_name = form.cleaned_data["company_name"].strip()
            company, _ = Company.objects.get_or_create(name=company_name)

            app_obj = form.save(commit=False)
            app_obj.company = company
            app_obj.save()

            return redirect("tracker:application_list")
    else:
        form = ApplicationForm(instance=app, initial={"company_name": app.company.name})

    return render(request, "tracker/application_form.html", {"form": form, "mode": "Edit"})

def export_applications_xlsx(request):
    wb = Workbook()
    ws = wb.active
    ws.title = "Applications"

    # Header row
    ws.append(["Company", "Title", "Status", "Date Applied", "Notes"])

    # Data rows
    for app in Application.objects.select_related("company").order_by("-date_applied"):
        ws.append([
            app.company.name,
            app.title,
            app.get_status_display(), 
            app.date_applied.isoformat() if app.date_applied else "",
            app.notes or "",
        ])

    # Write workbook to memory
    bio = BytesIO()
    wb.save(bio)
    bio.seek(0)

    resp = HttpResponse(
        bio.getvalue(),
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
    resp["Content-Disposition"] = 'attachment; filename="applications.xlsx"'
    return resp


def dashboard(request):
    # status counts
    status_counts = (
        Application.objects.values("status")
        .annotate(c=Count("id"))
        .order_by("status")
    )
    status_map = {row["status"]: row["c"] for row in status_counts}

    labels = [label for (value, label) in Application.Status.choices]
    values = [status_map.get(value, 0) for (value, _label) in Application.Status.choices]

    # time series: last 8 weeks
    today = datetime.date.today()
    start = today - datetime.timedelta(days=7 * 8)
    by_day = (
        Application.objects.filter(date_applied__gte=start)
        .values("date_applied")
        .annotate(c=Count("id"))
        .order_by("date_applied")
    )
    ts = {row["date_applied"].isoformat(): row["c"] for row in by_day}

    # build weekly buckets
    weeks = []
    week_values = []
    cursor = start
    while cursor <= today:
        week_start = cursor
        week_end = min(today, cursor + datetime.timedelta(days=6))
        key = f"{week_start.isoformat()}"

        count = 0
        d = week_start
        while d <= week_end:
            count += ts.get(d.isoformat(), 0)
            d += datetime.timedelta(days=1)

        weeks.append(key)
        week_values.append(count)
        cursor += datetime.timedelta(days=7)

    context = {
        "status_labels": labels,
        "status_values": values,
        "weekly_labels": weeks,
        "weekly_values": week_values,
    }
    return render(request, "tracker/dashboard.html", context)
