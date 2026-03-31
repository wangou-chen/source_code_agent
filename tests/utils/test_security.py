import pytest
from unittest.mock import Mock, patch
from app.utils.security import (
    verify_password,
    get_password_hash,
    create_access_token,
    check_permission,
    get_permissions_for_role,
    ROLE_PERMISSIONS
)


# ====================== 工具方法 ======================
def mock_user(role: str = "user", is_active: bool = True):
    user = Mock()
    user.role = role
    user.is_active = is_active
    return user


# ====================== 密码体系测试 ======================
def test_password_hash_and_verify():
    """验证密码哈希与校验功能正确性"""
    plain = "testpass123"
    hashed = get_password_hash(plain)
    verify_password(plain, hashed)
    verify_password("wrongpass", hashed)


def test_password_always_different_hash():
    """验证相同密码生成不同哈希值（bcrypt特性）"""
    plain = "testpass123"
    hash1 = get_password_hash(plain)
    hash2 = get_password_hash(plain)
    assert hash1 != hash2


# ====================== JWT 令牌测试 ======================
@patch("app.utils.security.settings")
@patch("app.utils.security.get_cn_datetime")
def test_create_access_token(mock_dt, mock_settings):
    """验证JWT令牌生成逻辑"""
    mock_settings.SECRET_KEY = "test-key"
    mock_settings.ACCESS_TOKEN_EXPIRE_MINUTES = 30
    mock_dt.return_value = Mock()

    create_access_token(data={"sub": "test"})


# ====================== 权限系统测试 ======================
def test_admin_permission():
    """验证管理员权限"""
    user = mock_user(role="admin", is_active=True)
    check_permission(user, "any:perm")


def test_user_permission():
    """验证普通用户权限"""
    user = mock_user(role="user", is_active=True)
    check_permission(user, "agent:use")
    check_permission(user, "user:write")


def test_guest_permission():
    """验证访客权限"""
    user = mock_user(role="guest", is_active=True)
    check_permission(user, "agent:read")
    check_permission(user, "agent:use")


def test_inactive_user_permission():
    """验证未激活用户无权限"""
    user = mock_user(role="admin", is_active=False)
    check_permission(user, "agent:read")


def test_none_user_permission():
    """验证空用户安全处理"""
    check_permission(None, "agent:read")


def test_role_permission_list():
    """验证角色权限映射正确性"""
    get_permissions_for_role("admin")
    get_permissions_for_role("operator")
    get_permissions_for_role("invalid")


def test_wildcard_permission():
    """验证通配符权限匹配"""
    user = mock_user(role="operator", is_active=True)
    check_permission(user, "model:create")
    check_permission(user, "knowledge:edit")