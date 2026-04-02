import csv
from datetime import datetime

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.utils import timezone

from .forms import ReportForm
from .models import Report


def _parse_date(value):
    if not value:
        return None
    try:
        return datetime.strptime(value, '%Y-%m-%d').date()
    except (ValueError, TypeError):
        return None


def _filtered_queryset(request):
    qs = Report.objects.select_related('user').order_by('-date_reported')
    date_from = _parse_date(request.GET.get('date_from'))
    date_to = _parse_date(request.GET.get('date_to'))
    if date_from:
        qs = qs.filter(date_reported__date__gte=date_from)
    if date_to:
        qs = qs.filter(date_reported__date__lte=date_to)
    status = request.GET.get('status')
    if status and status in dict(Report.STATUS_CHOICES):
        qs = qs.filter(status=status)
    return qs


def reports_dashboard(request):
    qs = _filtered_queryset(request)

    if request.GET.get('export') == 'csv':
        response = HttpResponse(content_type='text/csv; charset=utf-8')
        response['Content-Disposition'] = (
            'attachment; filename="cleanconnect_reports.csv"'
        )
        writer = csv.writer(response)
        writer.writerow(
            [
                'Tracking ID',
                'Issue',
                'Location',
                'Status',
                'Reported (UTC)',
                'Reporter',
            ]
        )
        for r in qs:
            writer.writerow(
                [
                    r.tracking_id,
                    r.issue_type,
                    r.location,
                    r.status,
                    timezone.localtime(r.date_reported).strftime('%Y-%m-%d %H:%M'),
                    r.user.username,
                ]
            )
        return response

    context = {
        'reports': qs,
        'date_from': request.GET.get('date_from', ''),
        'date_to': request.GET.get('date_to', ''),
        'status': request.GET.get('status', ''),
        'status_choices': Report.STATUS_CHOICES,
    }
    return render(request, 'reports/dashboard.html', context)


@login_required
def report_create(request):
    if request.method == 'POST':
        form = ReportForm(request.POST, request.FILES)
        if form.is_valid():
            report = form.save(commit=False)
            report.user = request.user
            report.save()
            messages.success(
                request,
                f'Report {report.tracking_id} was submitted successfully.',
            )
            return redirect('reports_dashboard')
    else:
        form = ReportForm()
    return render(request, 'reports/report_form.html', {'form': form})
