from rest_framework import serializers
from .models import UserProfile, Activity, Team, LeaderboardEntry, WorkoutSuggestion
from django.contrib.auth.models import User
from bson import ObjectId

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']

class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer()

    class Meta:
        model = UserProfile
        fields = ['user', 'bio', 'total_activities', 'total_duration']

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        if hasattr(instance, 'id') and isinstance(instance.id, ObjectId):
            representation['id'] = str(instance.id)
        return representation

class ActivitySerializer(serializers.ModelSerializer):
    user = UserSerializer()

    class Meta:
        model = Activity
        fields = ['id', 'user', 'activity_type', 'duration', 'calories_burned', 'date']

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        if hasattr(instance, 'id') and isinstance(instance.id, ObjectId):
            representation['id'] = str(instance.id)
        return representation

class TeamSerializer(serializers.ModelSerializer):
    members = UserSerializer(many=True)
    creator = UserSerializer()

    class Meta:
        model = Team
        fields = ['id', 'name', 'members', 'creator', 'created_at']

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        if hasattr(instance, 'id') and isinstance(instance.id, ObjectId):
            representation['id'] = str(instance.id)
        return representation

class LeaderboardEntrySerializer(serializers.ModelSerializer):
    user = UserSerializer()

    class Meta:
        model = LeaderboardEntry
        fields = ['id', 'user', 'score', 'date']

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        if hasattr(instance, 'id') and isinstance(instance.id, ObjectId):
            representation['id'] = str(instance.id)
        return representation

class WorkoutSuggestionSerializer(serializers.ModelSerializer):
    user = UserSerializer()

    class Meta:
        model = WorkoutSuggestion
        fields = ['id', 'user', 'suggestion', 'date']

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        if hasattr(instance, 'id') and isinstance(instance.id, ObjectId):
            representation['id'] = str(instance.id)
        return representation