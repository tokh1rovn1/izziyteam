from django.contrib import admin
from .models import Category, Service, Group, GroupMembership,Subscription

admin.site.register(Category)
admin.site.register(Service)
admin.site.register(Group)
admin.site.register(GroupMembership)
admin.site.register(Subscription)
