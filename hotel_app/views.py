import json
from datetime import date, datetime
from django.shortcuts import render
from django.http import JsonResponse
from .models import Rooms, Guests, Bookings, Services, ServiceOrders

def hotelAdmin(request):
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'book':
            room_id = request.POST.get('room_id')
            guest_id = request.POST.get('guest_id')
            check_in = request.POST.get('check_in')
            check_out = request.POST.get('check_out')
            try:
                room = Rooms.objects.get(pk=room_id)
                guest = Guests.objects.get(pk=guest_id)
                nights = (date.fromisoformat(check_out) - date.fromisoformat(check_in)).days
                if nights <= 0:
                    return JsonResponse({'success': False, 'error': 'Некорректные даты'})
                total = room.price_per_night * nights
                booking = Bookings.objects.create(
                    guest=guest,
                    room=room,
                    check_in_date=check_in,
                    check_out_date=check_out,
                    status='confirmed',
                    total_cost=total,
                    created_at=datetime.now()
                )
                room.status = 'booked'
                room.save()
                return JsonResponse({'success': True})
            except Exception as e:
                return JsonResponse({'success': False, 'error': str(e)})
        elif action == 'order_service':
            booking_id = request.POST.get('booking_id')
            service_id = request.POST.get('service_id')
            responsible = request.POST.get('responsible')
            try:
                booking = Bookings.objects.get(pk=booking_id)
                service = Services.objects.get(pk=service_id)
                order = ServiceOrders.objects.create(
                    booking=booking,
                    service=service,
                    order_date=date.today(),
                    quantity=1,
                    total_price=service.base_price,
                    status='ordered',
                    responsible_full_name=responsible
                )
                return JsonResponse({'success': True})
            except Exception as e:
                return JsonResponse({'success': False, 'error': str(e)})
        return JsonResponse({'success': False, 'error': 'Неизвестное действие'})

    rooms = Rooms.objects.all().order_by('room_number')
    for room in rooms:
        booking = Bookings.objects.filter(
            room=room,
            status__in=['checked_in', 'occupied']
        ).select_related('guest').order_by('-check_in_date').first()
        if booking and booking.guest:
            guest = booking.guest
            room.active_guest_full_name = f"{guest.last_name} {guest.first_name} {guest.middle_name or ''}".strip()
            room.active_guest_phone = guest.phone or '-'
            room.active_guest_email = guest.email or '-'
        else:
            room.active_guest_full_name = None

    all_services = Services.objects.all().order_by('name')

    bookings_raw = Bookings.objects.select_related('guest', 'room').values(
        'booking_id', 'room_id',
        'guest__last_name', 'guest__first_name', 'guest__middle_name',
        'check_in_date', 'check_out_date', 'status', 'total_cost'
    )
    bookings_list = []
    for b in bookings_raw:
        bookings_list.append({
            'booking_id': b['booking_id'],
            'room_id': b['room_id'],
            'guest_name': f"{b['guest__last_name']} {b['guest__first_name']} {b['guest__middle_name'] or ''}".strip(),
            'check_in': b['check_in_date'].isoformat(),
            'check_out': b['check_out_date'].isoformat(),
            'status': b['status'],
            'cost': float(b['total_cost']),
        })

    orders_raw = ServiceOrders.objects.select_related('booking', 'service').values(
        'service_order_id', 'booking_id', 'booking__room_id',
        'service__name', 'order_date', 'quantity', 'total_price',
        'status', 'responsible_full_name', 'responsible_photo'
    )
    orders_list = []
    for o in orders_raw:
        orders_list.append({
            'order_id': o['service_order_id'],
            'booking_id': o['booking_id'],
            'room_id': o['booking__room_id'],
            'service_name': o['service__name'],
            'order_date': o['order_date'].isoformat(),
            'quantity': o['quantity'],
            'total_price': float(o['total_price']),
            'status': o['status'],
            'responsible': o['responsible_full_name'],
            'responsible_photo': o['responsible_photo'] or '',
        })

    all_guests = Guests.objects.all()
    guests_list = [{'id': g.guest_id, 'name': f"{g.last_name} {g.first_name} {g.middle_name or ''}".strip()} for g in all_guests]

    context = {
        'rooms': rooms,
        'all_services': all_services,
        'bookings_json': json.dumps(bookings_list, ensure_ascii=False),
        'service_orders_json': json.dumps(orders_list, ensure_ascii=False),
        'guests_json': json.dumps(guests_list, ensure_ascii=False),
    }
    return render(request, 'hotelAdmin.html', context)
def index(request):
    return render(request, 'index.html')