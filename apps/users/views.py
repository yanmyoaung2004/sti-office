from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
# from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken, AccessToken
from rest_framework_simplejwt.exceptions import TokenError, InvalidToken
from .models import User, Department, RolePermission
from .serializers import (
    UserSerializer, DepartmentSerializer, RolePermissionSerializer,
    LoginSerializer, UserRegistrationSerializer
)


class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [permissions.IsAuthenticated]


class RolePermissionViewSet(viewsets.ModelViewSet):
    queryset = RolePermission.objects.all()
    serializer_class = RolePermissionSerializer
    permission_classes = [permissions.IsAuthenticated]


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=False, methods=['post'], permission_classes=[permissions.AllowAny])
    def login(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            
            # Generate JWT tokens
            refresh = RefreshToken.for_user(user)
            
            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'user': UserSerializer(user).data,
                'token_type': 'Bearer'
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                "status": "fail",
                "code": status.HTTP_400_BAD_REQUEST,
                "message": "Invalid credentials provided",
                "data": serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'], permission_classes=[permissions.AllowAny])
    def register(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            
            # Generate JWT tokens for newly registered user
            refresh = RefreshToken.for_user(user)
            
            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'user': UserSerializer(user).data,
                'token_type': 'Bearer'
            }, status=status.HTTP_201_CREATED)
        else:
            return Response({
                "status": "fail",
                "code": status.HTTP_400_BAD_REQUEST,
                "message": "Registration failed",
                "data": serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['post'], permission_classes=[permissions.AllowAny])
    def verify(self, request):
        """
        Verifies an access token and returns the associated user data.
        """
        token = request.data.get('token')
        if not token:
            return Response(
                {"error": "Token is required"}, 
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            # This will automatically check expiration and signature
            valid_data = AccessToken(token)
            user_id = valid_data['user_id']
            
            user = User.objects.get(id=user_id)
            
            return Response({
                "status": "success",
                "valid": True,
                "user": UserSerializer(user).data
            }, status=status.HTTP_200_OK)

        except (TokenError, InvalidToken):
            return Response({
                "status": "fail",
                "valid": False,
                "message": "Token is invalid or expired"
            }, status=status.HTTP_401_UNAUTHORIZED)
        except User.DoesNotExist:
            return Response({
                "status": "fail",
                "valid": False,
                "message": "User associated with this token no longer exists"
            }, status=status.HTTP_404_NOT_FOUND)
 
    @action(detail=False, methods=['post'], permission_classes=[permissions.AllowAny])
    def refresh(self, request):
        refresh_token = request.data.get('refresh')
        if not refresh_token:
            return Response(
                {'error': 'Refresh token is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        try:
            refresh = RefreshToken(refresh_token)
            access_token = refresh.access_token
            user = User.objects.get(id=refresh['user_id'])
            return Response({
                'access': str(access_token),
                'user': UserSerializer(user).data,
                'token_type': 'Bearer'
            })
        except Exception as e:
            return Response(
                {'error': 'Invalid refresh token'},
                status=status.HTTP_401_UNAUTHORIZED
            )

    @action(detail=False, methods=['get'])
    def me(self, request):
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)

    @action(detail=False, methods=['post'])
    def logout(self, request):
        try:
            refresh_token = request.data.get('refresh')
            if refresh_token:
                token = RefreshToken(refresh_token)
                token.blacklist()
            return Response({'message': 'Successfully logged out'})
        except Exception as e:
            return Response({'message': 'Logout successful (token may already be blacklisted)'})

    @action(detail=False, methods=['get'])
    def role_permissions(self, request):
        user = request.user
        permissions = RolePermission.objects.filter(role=user.role)
        serializer = RolePermissionSerializer(permissions, many=True)
        return Response(serializer.data)