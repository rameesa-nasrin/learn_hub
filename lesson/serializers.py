from rest_framework import serializers

from lesson.models import Lesson

class LessonSerializer(serializers.ModelSerializer):

    module = serializers.StringRelatedField()

    class Meta:

        model = Lesson

        fields = "__all__"

        read_only_fields = ["id","lesson_number","created_at"]

        