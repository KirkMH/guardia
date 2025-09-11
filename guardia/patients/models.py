from django.db import models
from datetime import datetime
from django.utils.translation import gettext_lazy as _

SEX_CHOICES = (
    ('M', _('Male')),
    ('F', _('Female')),
)

BLOOD_TYPE_CHOICES = (
    ('A', 'A'),
    ('A+', 'A+'),
    ('A-', 'A-'),
    ('B', 'B'),
    ('B+', 'B+'),
    ('B-', 'B-'),
    ('AB', 'AB'),
    ('AB+', 'AB+'),
    ('AB-', 'AB-'),
    ('O', 'O'),
    ('O+', 'O+'),
    ('O-', 'O-'),
)

RELATIONSHIP_CHOICES = (
    ('Parent', _('Parent')),
    ('Sibling', _('Sibling')),
    ('Spouse', _('Spouse')),
    ('Grandparent', _('Grandparent')),
    ('Grandchild', _('Grandchild')),
    ('Caregiver', _('Caregiver')),
    ('Other', _('Other')),
)

class Patient(models.Model):
    photo = models.ImageField(
        verbose_name=_('Photo'),
        help_text=_("Patient's photo"),
        upload_to='patients/', 
        blank=True, null=True
    )
    name = models.CharField(
        verbose_name=_("Name"),
        max_length=100
    )
    birth_date = models.DateField(
        verbose_name=_("Birth Date"),
        help_text=_("Patient's birth date")
    )
    sex = models.CharField(
        verbose_name=_("Sex"),
        max_length=1,
        choices=SEX_CHOICES
    )
    address_line_1 = models.CharField(
        verbose_name=_("Address Line 1"),
        help_text=_("Street number and name"),
        max_length=100
    )
    address_line_2 = models.CharField(
        verbose_name=_("Address Line 2"),
        help_text=_("Apartment, suite, building, etc."),
        max_length=100
    )
    city = models.CharField(max_length=100)
    province = models.CharField(max_length=100)
    zip_code = models.CharField(max_length=5)
    emergency_contact_name = models.CharField(
        verbose_name=_("Emergency Contact Name"),
        help_text=_("In case of emergency, please contact"),
        max_length=100
    )
    emergency_contact_phone = models.CharField(
        verbose_name=_("Emergency Contact Phone Number"),
        max_length=20
    )
    emergency_contact_relationship = models.CharField(
        verbose_name=_("Relationship to Patient"),
        max_length=20,
        choices=RELATIONSHIP_CHOICES
    )
    alt_emergency_contact_name = models.CharField(
        verbose_name=_("Alternate Emergency Contact"),
        max_length=100
    )
    alt_emergency_contact_phone = models.CharField(
        verbose_name=_("Alternate Emergency Contact Phone Number"),
        max_length=20
    )
    alt_emergency_contact_relationship = models.CharField(
        verbose_name=_("Relationship to Patient"),
        max_length=20,
        choices=RELATIONSHIP_CHOICES
    )
    diseases = models.TextField(
        verbose_name=_("Diseases"),
    )
    blood_type = models.CharField(
        max_length=3, 
        choices=BLOOD_TYPE_CHOICES
    )
    allergies = models.TextField(
        verbose_name=_("Allergies"),
    )
    medications = models.TextField(
        verbose_name=_("Medications"),
    )
    patient_url = models.CharField(
        max_length=200, 
        blank=True, 
        null=True,
        help_text="Auto-generated link to patient's profile"
    )
    
    
    def __str__(self):
        return self.name

    @property
    def age(self):
        today = datetime.now().date()
        birthdate = self.birth_date
        return (today.year - birthdate.year) - ((today.month, today.day) < (birthdate.month, birthdate.day))

    @property
    def full_sex(self):
        return 'Male' if self.sex == 'M' else 'Female'

    @property
    def full_address(self):
        return f"{self.address_line_1}, {self.address_line_2}, {self.city}, {self.province}, {self.zip_code}"

    @property
    def google_map_search_key(self):
        return f"{self.address_line_1}, {self.city}, {self.province}, {self.zip_code}"

    @property
    def google_map_search_url(self):
        return f"https://www.google.com/maps/search/?api=1&query={self.google_map_search_key}"