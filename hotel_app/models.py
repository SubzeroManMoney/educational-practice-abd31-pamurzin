# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Bookings(models.Model):
    booking_id = models.AutoField(primary_key=True)
    guest = models.ForeignKey('Guests', models.DO_NOTHING)
    room = models.ForeignKey('Rooms', models.DO_NOTHING)
    check_in_date = models.DateField()
    check_out_date = models.DateField()
    status = models.CharField(max_length=20)
    total_cost = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'bookings'


class Guests(models.Model):
    guest_id = models.AutoField(primary_key=True)
    last_name = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True, null=True)
    passport_number = models.CharField(unique=True, max_length=20)
    phone = models.CharField(max_length=30, blank=True, null=True)
    email = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'guests'


class Rooms(models.Model):
    room_id = models.AutoField(primary_key=True)
    room_number = models.CharField(unique=True, max_length=10)
    category = models.CharField(max_length=50)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20)
    photo = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'rooms'


class ServiceOrders(models.Model):
    service_order_id = models.AutoField(primary_key=True)
    booking = models.ForeignKey(Bookings, models.DO_NOTHING)
    service = models.ForeignKey('Services', models.DO_NOTHING)
    order_date = models.DateField()
    quantity = models.IntegerField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20)
    responsible_full_name = models.CharField(max_length=200)
    responsible_photo = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'service_orders'


class Services(models.Model):
    service_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=200)
    base_price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'services'
