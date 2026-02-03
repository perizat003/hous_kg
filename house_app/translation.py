from modeltranslation.translator import register, TranslationOptions
from .models import Property, City, Region, District


@register(Property)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('title', 'description')


@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)


@register(Region)
class RegionTranslationOptions(TranslationOptions):
    fields = ('region_name',)


@register(District)
class DistrictTranslationOptions(TranslationOptions):
    fields = ('district_name',)
