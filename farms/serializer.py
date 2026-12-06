from rest_framework import serializers
from .models import Farm,PickPost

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


class PickPostSerializer(serializers.ModelSerializer):    
    farm_name=serializers.CharField(source='farm.name',read_only=True)

    class Meta:
        model=PickPost
        fields=['id','farm','farm_name','crop_name','price_per_kg','total_kg',
                'kg_left', 'available_from', 'available_until', 'status', 'note', 'updated_at']
        extra_kwargs={'kg_left':{'required':False}}


    def validate_farm(self,farm):
        if farm.owner != self.context['request'].user:
            raise serializers.ValidationError('You can only post for your own farms')
        return farm

    def validate(self, attrs):
        inst = self.instance
        total = attrs.get('total_kg', getattr(inst, 'total_kg', None))
        left = attrs.get('kg_left', getattr(inst, 'kg_left', total))
        start = attrs.get('available_from', getattr(inst, 'available_from', None))
        end = attrs.get('available_until', getattr(inst, 'available_until', None))

        if total is not None and left is not None and left > total:
            raise serializers.ValidationError({'kg_left': 'Cannot be more than total_kg.'})
        if start and end and end < start:
            raise serializers.ValidationError({'available_until': 'Cannot be before available_from.'})
        return attrs


    def create(self, validated_data):
        validated_data.setdefault('kg_left',validated_data['total_kg'])
        return super().create(validated_data)