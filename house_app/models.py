from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(null=True, blank=True)
    ROLE_CHOICES = (

        ('seller', 'seller'),
        ('buyer', 'buyer')
    )
    user_role = models.CharField(max_length=32, choices=ROLE_CHOICES, default='buyer')

    created_date = models.DateTimeField(auto_now_add=True)

    groups = models.ManyToManyField(
        Group,
        related_name='house_app_user_groups',
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups'
    )
    user_permissions = models.ManyToManyField(
        Permission,
        related_name='house_app_user_permissions',
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions'
    )

    def __str__(self):
        return self.username


class City(models.Model):
    city_name = models.CharField(max_length=64, unique=True)

    def __str__(self):
        return self.city_name


class Region(models.Model):
        region_name = models.CharField(max_length=64)
        city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='regions')

        def __str__(self):
            return f"{self.region_name} ({self.city})"



class District(models.Model):
    district_name = models.CharField(max_length=64)
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='districts')

    def __str__(self):
        return f"{self.district_name} ({self.region})"


class Property(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    PROPERTY_TYPE_CHOICES = (
        ('apartment', 'apartment'),
        ('house', 'house'),
        ('area', 'area'),
        ('commercial', 'commercial'),
    )
    property_type = models.CharField(max_length=32, choices=PROPERTY_TYPE_CHOICES)

    address = models.CharField(max_length=140)
    area = models.DecimalField(max_digits=10, decimal_places=2)
    price = models.PositiveIntegerField()
    room_number = models.PositiveIntegerField(null=True, blank=True)
    floor = models.PositiveIntegerField(null=True, blank=True)
    total_floor = models.PositiveIntegerField(null=True, blank=True)

    documents = models.BooleanField(default=False)

    CONDITION_CHOICES = (
        ('homemade', 'homemade'),
        ('renovation', 'renovation'),
        ('good', 'good'),
        ('average', 'average'),
        ('unfinished', 'unfinished')
    )
    condition = models.CharField(max_length=32, choices= CONDITION_CHOICES )

    district = models.ForeignKey(District, on_delete=models.CASCADE, related_name='property_districts')
    seller = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='property_user')

    created_date = models.DateTimeField(auto_now_add=True)

    def get_avg_rating(self):
        reviews = self.property_reviews.all()
        if reviews.exists():
            return round(sum(i.rating for i in reviews) / reviews.count(), 1)
        return 0

    def get_count_people(self):
        reviews = self.property_reviews.all()
        return reviews.count()

    def __str__(self):
        return self.title

class PropertyImages(models.Model):
    images = models.ImageField(upload_to='property_images/')

    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='property_images')


class Review(models.Model):
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='property_reviews')
    author = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='user_buyer')

    class Meta:
        unique_together = ('property', 'author')

    def __str__(self):
        return f"{self.author}, {self.property}, {self.rating},"


class House(models.Model):
    GrLivArea = models.IntegerField()
    YearBuilt = models.IntegerField()
    GarageCars = models.IntegerField()
    TotalBsmtSF = models.IntegerField()
    FullBath = models.IntegerField()
    OverallQual = models.IntegerField()
    Neighborhood = models.CharField(max_length=50)
    predicted_price = models.FloatField(null=True, blank=True)