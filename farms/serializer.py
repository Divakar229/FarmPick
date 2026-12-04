from rest_framework import serializers
from .models import Farm

class FarmSerializer(serializers.ModelSerializer):
    owner=serializers.StringRelatedField()
    organic_verified=serializers.SerializerMethodField()


    class Meta:
        model=Farm
        fields = ['id', 'owner', 'name', 'district', 'address', 'timings', 'entry_fee',
                  'phone', 'description', 'organic_claim', 'certificate_number',
                  'organic_verified', 'verification_status', 'rejection_reason', 'created_at']
        read_only_fields=['verfication_status','rejection_reason','created_at']

    def get_organic_verified(self,obj):
        return obj.organic_claim and obj.verification_status == Farm.Status.VERIFIED
