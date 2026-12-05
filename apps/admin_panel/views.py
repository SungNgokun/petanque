from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q, Count
from apps.registrations.models import Registration
from apps.admin_panel.models import Announcement
from django.contrib.auth import logout

@staff_member_required
def admin_manage(request):
    # 1. ถ้าแอดมินกดบันทึกข้อความประกาศ
    if request.method == 'POST' and 'announcement_text' in request.POST:
        text = request.POST.get('announcement_text', '').strip()
        is_active = request.POST.get('is_active') == 'on'
        ann, _ = Announcement.objects.get_or_create(id=1)
        ann.text = text if text else 'ยินดีต้อนรับสู่การแข่งขันเปตอง'
        ann.is_active = is_active
        ann.save()
        return redirect('admin_manage')

    # 2. ค้นหา + กรอง
    q = request.GET.get('q', '').strip()
    status_filter = request.GET.get('status', '')
    teams = Registration.objects.select_related('payment').all()

    # 3. นับยอดแต่ละสถานะ
    counts = Registration.objects.values('status').annotate(c=Count('id'))
    count_map = {c['status']: c['c'] for c in counts}
    stats = {
        'total': Registration.objects.count(),
        'pending': count_map.get('PENDING', 0),
        'approved': count_map.get('APPROVED', 0),
        'slip': count_map.get('SLIP_SUBMITTED', 0),
        'completed': count_map.get('COMPLETED', 0),
    }

    # 4. กรองตามค้นหา
    if q:
        teams = teams.filter(
            Q(team_name__icontains=q) |
            Q(player1__icontains=q) |
            Q(player2__icontains=q) |
            Q(phone__icontains=q)
        )
    if status_filter:
        teams = teams.filter(status=status_filter)

    teams = teams.order_by('created_at')
    announcement = Announcement.objects.filter(id=1).first()

    return render(request, 'admin_panel/admin_manage.html', {
        'teams': teams,
        'stats': stats,
        'q': q,
        'status_filter': status_filter,
        'announcement': announcement,
    })

@staff_member_required
def admin_action(request, pk):
    team = get_object_or_404(Registration, pk=pk)
    action = request.POST.get('action')

    if action == 'approve':
        if team.status == 'PENDING':
            team.status = 'APPROVED'
            team.save()

    elif action == 'reject_team':
        team.delete()
        return redirect('admin_manage')

    # --- ใหม่: Dropdown เปลี่ยนสถานะ ---
    elif action == 'change_status':
        new_status = request.POST.get('new_status')
        if new_status in ['PENDING', 'APPROVED', 'SLIP_SUBMITTED', 'COMPLETED']:
            team.status = new_status
            team.save()
            # ซิงค์กับ Payment ให้ตรงกันด้วย
            if hasattr(team, 'payment') and team.payment:
                if new_status == 'COMPLETED':
                    team.payment.status = 'VERIFIED'
                    team.payment.verified_at = timezone.now()
                    team.payment.save()
                elif new_status == 'APPROVED' and team.payment.status == 'VERIFIED':
                    # ถ้าดึงกลับจาก COMPLETED -> ให้กลับเป็นรอตรวจสลิป / รอจ่าย
                    team.payment.status = 'PENDING'
                    team.payment.save()

    elif action == 'verify_payment':
        if team.status == 'SLIP_SUBMITTED':
            team.status = 'COMPLETED'
            team.save()
            if hasattr(team, 'payment'):
                team.payment.status = 'VERIFIED'
                team.payment.verified_at = timezone.now()
                team.payment.save()

    elif action == 'reject_slip':
        if team.status == 'SLIP_SUBMITTED':
            team.status = 'APPROVED'
            team.save()
            if hasattr(team, 'payment'):
                team.payment.status = 'REJECTED'
                team.payment.save()

    return redirect('admin_manage')

@staff_member_required
def admin_bulk_action(request):
    if request.method == 'POST':
        ids = request.POST.getlist('team_ids')
        action = request.POST.get('bulk_action')
        if action == 'approve_all':
            Registration.objects.filter(id__in=ids, status='PENDING').update(status='APPROVED')
        elif action == 'verify_all':
            teams = Registration.objects.filter(id__in=ids, status='SLIP_SUBMITTED')
            for t in teams:
                t.status = 'COMPLETED'
                t.save()
                if hasattr(t, 'payment'):
                    t.payment.status = 'VERIFIED'
                    t.payment.verified_at = timezone.now()
                    t.payment.save()
    return redirect('admin_manage')




@staff_member_required
def admin_logout(request):
    logout(request)
    return redirect('bracket')  # เปลี่ยนเป็น URL ของหน้าหลักของคุณ