"""مولّد تلقائياً — مكتبة macaw_auth لـ APL.

مكتبة macaw_auth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية macaw_auth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MACAW_AUTH_FUNCS = {
    "مكتبة_فونكتيونس_اسوم_رول_مين": "macaw_auth.functions.assume_role.main",
    "مكتبة_فونكتيونس_كومون_ارن_فاليداتيون": "macaw_auth.functions.common.arn_validation",
    "مكتبة_فونكتيونس_كومون_كومون_فونكتيون_خطأ": "macaw_auth.functions.common.CommonFunctionError",
    "مكتبة_فونكتيونس_لوجين_جلب_وسيرنام": "macaw_auth.functions.login.get_username",
    "مكتبة_فونكتيونس_لوجين_مين": "macaw_auth.functions.login.main",
    "مكتبة_فونكتيونس_ويب_لوجون_مين": "macaw_auth.functions.web_logon.main",
    "مكتبة_كلاسيس_ستس_سامل_اوستس_سيرفيك": "macaw_auth.classes.sts_saml.AWSSTSService",
    "مكتبة_كلاسيس_ستس_سامل_اوستس_سيرفيك_اسوم": "macaw_auth.classes.sts_saml.AWSSTSService.assume",
    "مكتبة_كلاسيس_ستس_سامل_اوستس_سيرفيك_اسوم_رول": "macaw_auth.classes.sts_saml.AWSSTSService.assume_role",
    "مكتبة_كلاسيس_ستس_سامل_اوستس_سيرفيك_اسوم_رول_ويث_سامل": "macaw_auth.classes.sts_saml.AWSSTSService.assume_role_with_saml",
    "مكتبة_كلاسيس_ستس_سامل_اوستس_سيرفيك_جلب_اوثوريزيد_روليس": "macaw_auth.classes.sts_saml.AWSSTSService.get_authorized_roles",
    "مكتبة_كلاسيس_ستس_سامل_اوستس_سيرفيك_جلب_رول_سيسيون_اسم": "macaw_auth.classes.sts_saml.AWSSTSService.get_role_session_name",
    "مكتبة_كلاسيس_ستس_سامل_اوستس_سيرفيك_جينيرات_ارن": "macaw_auth.classes.sts_saml.AWSSTSService.generate_arn",
    "مكتبة_كلاسيس_ستس_سامل_اوستس_سيرفيك_لوجين": "macaw_auth.classes.sts_saml.AWSSTSService.login",
    "مكتبة_كلاسيس_كونفيجوراتيون_كونفيجوراتيون": "macaw_auth.classes.configuration.Configuration",
    "مكتبة_كلاسيس_كونفيجوراتيون_كونفيجوراتيون_ارج_إلى_نص": "macaw_auth.classes.configuration.Configuration.arg_to_string",
    "مكتبة_كلاسيس_كونفيجوراتيون_كونفيجوراتيون_اكتب_إعداد": "macaw_auth.classes.configuration.Configuration.write_config",
    "مكتبة_كلاسيس_كونفيجوراتيون_كونفيجوراتيون_بارس_إعداد_باراميتيرس": "macaw_auth.classes.configuration.Configuration.parse_config_parameters",
    "مكتبة_كلاسيس_كونفيجوراتيون_كونفيجوراتيون_جلب_إعداد_سيتينج": "macaw_auth.classes.configuration.Configuration.get_config_setting",
    "مكتبة_كلاسيس_كونفيجوراتيون_كونفيجوراتيون_خطأ": "macaw_auth.classes.configuration.ConfigurationError",
    "مكتبة_كلاسيس_كونفيجوراتيون_كونفيجوراتيون_سيليكت_إعداد_سيكتيون": "macaw_auth.classes.configuration.Configuration.select_config_section",
    "مكتبة_كلاسيس_كونفيجوراتيون_كونفيجوراتيون_سيليكت_إعداد_ملف_مسار": "macaw_auth.classes.configuration.Configuration.select_config_file_path",
    "مكتبة_كلاسيس_كونفيجوراتيون_كونفيجوراتيون_ضبط_إعداد_قيمة": "macaw_auth.classes.configuration.Configuration.set_config_value",
    "مكتبة_كلاسيس_كونفيجوراتيون_كونفيجوراتيون_ينيتياليز_إعداد": "macaw_auth.classes.configuration.Configuration.initialize_config",
    "مكتبة_كلاسيس_وسير_كريدينتيالس_وسير_كريدينتيالس": "macaw_auth.classes.user_credentials.UserCredentials",
    "مكتبة_كلاسيس_وسير_كريدينتيالس_وسير_كريدينتيالس_تشيك_يف_باسورد_ستوريد": "macaw_auth.classes.user_credentials.UserCredentials.check_if_password_stored",
    "مكتبة_كلاسيس_وسير_كريدينتيالس_وسير_كريدينتيالس_جلب_كيرينج_باسورد": "macaw_auth.classes.user_credentials.UserCredentials.get_keyring_password",
    "مكتبة_كلاسيس_وسير_كريدينتيالس_وسير_كريدينتيالس_ضبط_كيرينج_باسورد": "macaw_auth.classes.user_credentials.UserCredentials.set_keyring_password",
    "مكتبة_كلاسيس_وسيرنام_فاليداتيون_وسيرنام_فاليداتيون": "macaw_auth.classes.username_validation.UsernameValidation",
    "مكتبة_كلاسيس_وسيرنام_فاليداتيون_وسيرنام_فاليداتيون_تشيك_دومين_نهاية": "macaw_auth.classes.username_validation.UsernameValidation.check_domain_end",
    "مكتبة_كلاسيس_وسيرنام_فاليداتيون_وسيرنام_فاليداتيون_تشيك_سينجل_عند": "macaw_auth.classes.username_validation.UsernameValidation.check_single_at",
    "مكتبة_كلاسيس_وسيرنام_فاليداتيون_وسيرنام_فاليداتيون_تشيك_كل": "macaw_auth.classes.username_validation.UsernameValidation.check_all",
    "مكتبة_كلاسيس_وسيرنام_فاليداتيون_وسيرنام_فاليداتيون_تشيك_ينفاليد_سيمبولس": "macaw_auth.classes.username_validation.UsernameValidation.check_invalid_symbols",
    "مكتبة_كلاسيس_وسيرنام_فاليداتيون_وسيرنام_فاليداتيون_ستارتس_الفانوميريك": "macaw_auth.classes.username_validation.UsernameValidation.starts_alphanumeric",
    "مكتبة_كلاسيس_وسيرنام_فاليداتيون_وسيرنام_فاليداتيون_ستريب_فاليد_سيمبولس": "macaw_auth.classes.username_validation.UsernameValidation.strip_valid_symbols",
    "مكتبة_كلاسيس_وسيرنام_فاليداتيون_وسيرنام_فاليداتيون_قسّم_وسيرنام": "macaw_auth.classes.username_validation.UsernameValidation.split_username",
    "مكتبة_كلاسيس_وسيرنام_فاليداتيون_وسيرنام_فاليداتيون_نهاية_الفانوميريك": "macaw_auth.classes.username_validation.UsernameValidation.ends_alphanumeric",
    "مكتبة_كلاسيس_وسيرنام_فاليداتيون_وسيرنام_فاليداتيون_هل_التالي_الفانوم": "macaw_auth.classes.username_validation.UsernameValidation.is_next_alphanum",
    "مكتبة_كلاسيس_وسيرنام_فاليداتيون_ينفاليد_وسيرنام_خطأ": "macaw_auth.classes.username_validation.InvalidUsernameError",
    "مكتبة_كلاسيس_يدب_كونيكتيون_SAML_اسيرتيون": "macaw_auth.classes.idp_connection.SAMLAssertion",
    "مكتبة_كلاسيس_يدب_كونيكتيون_SAML_اسيرتيون_إنشاء_ويب_فورم_بيلود": "macaw_auth.classes.idp_connection.SAMLAssertion.create_web_form_payload",
    "مكتبة_كلاسيس_يدب_كونيكتيون_SAML_اسيرتيون_اوثينتيكات_إلى_ويب_فورم": "macaw_auth.classes.idp_connection.SAMLAssertion.authenticate_to_web_form",
    "مكتبة_كلاسيس_يدب_كونيكتيون_SAML_اسيرتيون_اوثينتيكات_ويث_مفا": "macaw_auth.classes.idp_connection.SAMLAssertion.authenticate_with_mfa",
    "مكتبة_كلاسيس_يدب_كونيكتيون_SAML_اسيرتيون_جلب_سامل_اسيرتيون": "macaw_auth.classes.idp_connection.SAMLAssertion.get_saml_assertion",
    "مكتبة_كلاسيس_يدب_كونيكتيون_SAML_اسيرتيون_جلب_فيب_كود": "macaw_auth.classes.idp_connection.SAMLAssertion.get_vip_code",
    "مكتبة_كلاسيس_يدب_كونيكتيون_SAML_اسيرتيون_ماك_سامل_ريكويست": "macaw_auth.classes.idp_connection.SAMLAssertion.make_saml_request",
    "مكتبة_كلاسيس_يدب_كونيكتيون_اوثينتيكاتيون_خطأ": "macaw_auth.classes.idp_connection.AuthenticationError",
    "مكتبة_مين_ارج_سيتوب": "macaw_auth.main.arg_setup",
    "مكتبة_مين_سيتوب_اسوميرول_بارسير": "macaw_auth.main.setup_assumerole_parser",
    "مكتبة_مين_سيتوب_تيميليفت_بارسير": "macaw_auth.main.setup_timeleft_parser",
    "مكتبة_مين_سيتوب_ريفريش_بارسير": "macaw_auth.main.setup_refresh_parser",
    "مكتبة_مين_سيتوب_سم_بارسير": "macaw_auth.main.setup_ssm_parser",
    "مكتبة_مين_سيتوب_كوديكوميت_بارسير": "macaw_auth.main.setup_codecommit_parser",
    "مكتبة_مين_سيتوب_لوجين_بارسير": "macaw_auth.main.setup_login_parser",
    "مكتبة_مين_سيتوب_مين_بارسير": "macaw_auth.main.setup_main_parser",
    "مكتبة_مين_سيتوب_ويب_بارسير": "macaw_auth.main.setup_web_parser",
    "مكتبة_مين_سيتوب_يكرلوجين_بارسير": "macaw_auth.main.setup_ecrlogin_parser",
    "مكتبة_مين_مين": "macaw_auth.main.main",
}

MACAW_AUTH_CONSTS = {
}

IMPORT_MODULES = ['macaw_auth', 'macaw_auth.classes.configuration', 'macaw_auth.classes.idp_connection', 'macaw_auth.classes.sts_saml', 'macaw_auth.classes.user_credentials', 'macaw_auth.classes.username_validation', 'macaw_auth.functions.assume_role', 'macaw_auth.functions.common', 'macaw_auth.functions.login', 'macaw_auth.functions.web_logon', 'macaw_auth.main']
IMPORT_CHECK = r"(?<![\w.])(?:macaw_auth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MACAW_AUTH_HELP = [
    "# macaw_auth - مكتبة macaw_auth للغة APL",
]

_MACAW_AUTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _macaw_auth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MACAW_AUTH_CONSTS:
        return MACAW_AUTH_CONSTS[word]
    if word in MACAW_AUTH_FUNCS:
        return MACAW_AUTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MACAW_AUTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MACAW_AUTH_TOKEN.sub(_macaw_auth_replace, text)
