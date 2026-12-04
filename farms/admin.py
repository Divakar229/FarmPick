from django.contrib import admin
from .models import Farm

# Register your models here.

@admin.register(Farm)
class FarmAdmin(admin.ModelAdmin):
    list_display=['name','owner','district','verification_status','created_at']
    list_filter=['verification_status','district']
    search_fields=['name','owner__username']
    actions=['verify_farms','reject_farms']

    @admin.action(description='verify selected farms')
    def verify_farms(self,request,queryset):
        updated=queryset.update(verification_status=Farm.Status.VERIFIED,rejection_reason='')
        self.message_user(request,f'{updated} farms(s) verified')


    @admin.action(description='Reject selected farms')
    def reject_farms(self,request,queryset):
        updated=queryset.update(verification_status=Farm.Status.REJECTED,)
        self.message_user(request,f"{updated} farms(s) rejected.Add a reason on each farm page")
    
