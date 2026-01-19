from rest_framework import serializers


class ResumeDataSerializer(serializers.Serializer):
    name = serializers.CharField()
    email = serializers.CharField()
    phone = serializers.CharField()
    skills = serializers.ListField()
    education = serializers.ListField()
    experience = serializers.ListField()