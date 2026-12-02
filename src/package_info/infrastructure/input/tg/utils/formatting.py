import html

from package_info.domain.model.package_info import PackageInfo


def format_package(package: PackageInfo) -> str:
    text = (
        f"📦 <b>{html.escape(package.name)}</b> {html.escape(package.version)} "
        f"({html.escape(package.repository)})\n\n"
        f"{html.escape(package.description)}"
    )
    if package.url:
        text += f"\n\n🔗 {html.escape(package.url)}"
    return text
