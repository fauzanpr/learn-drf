from rest_framework.serializers import ModelSerializer
from .models import Finance
from tag.serializers import TagSerializer

class FinanceSerializer(ModelSerializer):
    tags_display = TagSerializer(source="tags",many=True, read_only=True)
    
    class Meta:
        model = Finance
        fields = ["id", "name", "amount", "finance_type", "tags", "tags_display"]