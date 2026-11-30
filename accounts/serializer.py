from rest_framework import serializers

from accounts.models import User

class UserSerializer(serializers.ModelSerializer):

    class Meta:

        model=User

        fields=["id","username","email","password","phone","is_superuser"]

        read_only_fields=["id"]

    def create(self, validated_data):
        if validated_data.get("is_superuser")==True:
            validated_data.pop("is_superuser")
            return User.objects.create_superuser(**validated_data)
        else:
            return User.objects.create_user(**validated_data)

        #get here is dictionary get from formdata i.e, validated_data here

        #pop is used because when create_superuser is called it automaticallly gives is_superuser =true so there will be 2 superuser=true