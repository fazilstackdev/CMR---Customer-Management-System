# import django_filters
# from.models import*

# class Orderfilter(django_filters.FilterSet):
#     class Mata:
#         model=Order
#         fields='__all__'


# filters.py
import django_filters
from .models import Order  # بهتر است فقط مدل مورد نیاز را import کنید
from django_filters import DateFilter,CharFilter
class Orderfilter(django_filters.FilterSet):
    start_date=DateFilter(field_name='date_created',lookup_expr="gte")
    end_date=DateFilter(field_name='date_created',lookup_expr='lte')
    note=CharFilter(field_name='note',lookup_expr='icontains')
    
    class Meta:
        model = Order
        fields = '__all__'  # یا می‌توانید فیلدهای خاص را مشخص کنید
        exclude=['customer','date_created']
        
        
