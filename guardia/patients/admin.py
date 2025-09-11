from django.contrib import admin
from django.utils.html import format_html
from .models import Patient
from django.contrib.auth.models import Group

# set the title of the admin site
admin.site.site_title = 'GUARDIA'
admin.site.site_header = 'GUARDIA: A Wearable QR-Code Identification and Assistance Device for Wandering Individuals'
admin.site.index_title = "Administrator's Dashboard"


# unregister Groups
admin.site.unregister(Group)

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('name', 'birth_date', 'sex', 'emergency_contact_name', 'emergency_contact_phone')

    readonly_fields = ('patient_url', 'photo_preview',)  # add preview here

    fieldsets = (
        (None, {
            'fields': (
                'photo', 
                'photo_preview',   # show image preview after upload
                'patient_url',
                'name', 
                'birth_date', 
                'sex', 
                'blood_type', 'diseases', 'allergies', 'medications',
            )
        }),
        ('Address', {
            'fields': (
                'address_line_1', 
                'address_line_2',
                'city', 'province', 'zip_code',
            )
        }),
        ('Emergency Contact', {
            'fields': (
                'emergency_contact_name',
                'emergency_contact_phone',
                'emergency_contact_relationship',
                'alt_emergency_contact_name',
                'alt_emergency_contact_phone',
                'alt_emergency_contact_relationship',
            )
        }),
    )

    def photo_preview(self, obj):
        if obj.photo:
            return format_html('<img src="{}" style="max-height: 200px; border-radius: 8px;" />', obj.photo.url)
        return "No photo uploaded"
    photo_preview.short_description = "Photo Preview"

    def save_model(self, request, obj, form, change):
        """Auto-generate patient_url after saving."""
        super().save_model(request, obj, form, change)
        if not obj.patient_url:
            scheme = "https" if request.is_secure() else "http"
            domain = request.get_host()
            obj.patient_url = f"{scheme}://{domain}/patient/{obj.pk}"
            obj.save()