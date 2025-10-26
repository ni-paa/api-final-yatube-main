from rest_framework import permissions


class UserAcess(permissions.BasePermission):

    def has_permission(self, request, view):
        return (
            request.method in permissions.SAFE_METHODS
            or request.user.is_authenticated
        )

    def has_object_permission(self, request, view, obj_name):
        return (
            request.method in permissions.SAFE_METHODS
            or obj_name.author == request.user
        )
