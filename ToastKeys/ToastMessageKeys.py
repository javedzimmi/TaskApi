class ToastMessageKeys:
    # Auth / Signup / Login
    EMAIL_EXIST = "📧 Email already exists"
    EMAIL_NOT_REGISTERED = "📭 Email is not registered"
    EMAIL_NOT_VERIFIED = "🚫 Login blocked: email is not verified"
    EMAIL_VERIFIED = "ℹ️ Email already verified"
    EMAIL_VERIFIED_SUCCESS = "✅ Email verified successfully"

    PASSWORD_NOT_MATCH = "❌ Passwords do not match"
    WRONG_PASSWORD = "🔐 Invalid password"
    WEAK_PASSWORD = "⚠️ Password is too weak"

    SIGNUP_SUCCESS_EMAIL_VERIFY = (
        "🎉 Signup successful! Please verify your email to continue"
    )

    LOGIN_SUCCESS = "✅ User logged in successfully"
    LOGOUT_USER = "👋 User logged out successfully"

    INTERNAL_SERVER_ERROR = (
        "🔥 Internal server error. Please try again later"
    )

    USER_NOT_FOUND = "❌ User not found"
    DELETE_USER = "🗑️ User deleted successfully"

    OLD_PASSWORD_INCORRECT = "❌ Old password is incorrect"

    # OTP / Password Reset
    INVALID_OTP = "❌ Invalid OTP"
    OTP_EXPIRED = "⌛ OTP has expired"
    OTP_SENT = "📨 OTP has been sent to your email"
    OTP_NOT_VERIFIED = "⚠️ OTP not verified"

    PASSWORD_RESET = "🔁 Password reset successfully"

    # Permission
    PERMISSION_CREATE = "✅ Permission created successfully"
    PERMISSION_UPDATE = "✏️ Permission updated successfully"
    PERMISSION_DELETE = "🗑️ Permission deleted successfully"

    PERMISSION_EXIST = "⚠️ Permission already exists"
    PERMISSION_NOT_FOUND = "❌ Permission not found"
    UPDATE_PERMISSION_EXIST = (
        "⚠️ Permission with this module and action already exists"
    )

    # Role
    ROLE_CREATE = "✅ Role created successfully"
    ROLE_UPDATE = "✏️ Role updated successfully"
    ROLE_DELETE = "🗑️ Role deleted successfully"

    ROLE_NOT_FOUND = "❌ Role not found"
    ROLE_EXIST = "⚠️ Role already exists"
    ROLE_ASSIGN = "🔗 Role assigned successfully"

    DELETE_USER_ROLE = "🧹 User role removed successfully"

    # User Role
    USER_ROLE_CREATE = "✅ User role created successfully"
    USER_ROLE_UPDATE = "✏️ User role updated successfully"
    USER_ROLE_DELETE = "🗑️ User role deleted successfully"

    USER_ROLE_NOT_FOUND = "❌ User role not found"
    USER_ROLE_EXIST = "⚠️ User role already exists"
    LANGUAGE_UPDATED = "Language updated successfully"
    
    
    ACCESS_DENIED = "Access denied"
    COMPANY_CANNOT_DELETE_ITSELF = "Company cannot delete itself"

    DESIGNATION_NOT_FOUND = "Designation not found"

    DESIGNATION_ALREADY_EXISTS = "Designation already exists"
    DESIGNATION_CREATED_SUCCESSFULLY = "Designation created successfully"
    DESIGNATION_UPDATED_SUCCESSFULLY = "Designation updated successfully"
    DESIGNATION_DELETED_SUCCESSFULLY = "Designation deleted successfully"
    
