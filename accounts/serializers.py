from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password


User=get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True,validators=[validate_password])

    class Meta:
        model=User
        fields=['username','email','password','role','phone']
        extra_kwargs={'email':{'required':True}}  #extra_kwargs is used to provide additional configurations to existing serializer fields.


    def create(self,validated_data):
        return User.objects.create_user(**validated_data)


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['id','username','email','role','phone']
        read_only_fields=['id','username','role']