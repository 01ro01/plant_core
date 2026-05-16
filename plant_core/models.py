from django.db import models

# ─── Category Choices ────────────────────────────────────────────
CATEGORY_CHOICES = [
    ('indoor', 'Indoor'),
    ('outdoor', 'Outdoor'),
]

WATERING_FREQUENCY_CHOICES = [
    ('daily', 'Daily'),
    ('every_2_days', 'Every 2 Days'),
    ('weekly', 'Weekly'),
    ('biweekly', 'Bi-Weekly'),
    ('monthly', 'Monthly'),
]

# ─── Main Plant Model ─────────────────────────────────────────────
class Plant(models.Model):

    # Basic Info
    name = models.CharField(
        max_length=200,
        help_text="Enter the plant's name (e.g. Rose, Cactus)"
    )
    category = models.CharField(
        max_length=10,
        choices=CATEGORY_CHOICES,
        default='indoor',
        help_text="Is this an indoor or outdoor plant?"
    )

    # Watering Schedule
    watering_frequency = models.CharField(
        max_length=20,
        choices=WATERING_FREQUENCY_CHOICES,
        default='weekly',
        help_text="How often should this plant be watered?"
    )
    watering_amount_ml = models.PositiveIntegerField(
        default=250,
        help_text="How much water per session in milliliters?"
    )
    watering_notes = models.TextField(
        blank=True,
        help_text="Any extra watering tips (e.g. avoid overwatering)"
    )

    # Fertilizer Details
    fertilizer_name = models.CharField(
        max_length=200,
        blank=True,
        help_text="Name of the fertilizer (e.g. NPK 10-10-10)"
    )
    fertilizer_frequency = models.CharField(
        max_length=200,
        blank=True,
        help_text="How often to fertilize (e.g. once a month)"
    )
    fertilizer_instructions = models.TextField(
        blank=True,
        help_text="Step-by-step fertilizer application instructions"
    )

    # Soil Instructions
    soil_instructions = models.TextField(
        blank=True,
        help_text="How to prepare the soil for this plant"
    )
    soil_image = models.ImageField(
        upload_to='soil_images/',
        blank=True,
        null=True,
        help_text="Upload an image showing the soil preparation"
    )

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # ─── String Representation ────────────────────────────────────
    def __str__(self):
        return f"{self.name} ({self.get_category_display()})"

    # ─── Meta Options ─────────────────────────────────────────────
    class Meta:
        ordering = ['name']
        verbose_name = 'Plant'
        verbose_name_plural = 'Plants'