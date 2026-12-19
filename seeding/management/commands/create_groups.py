from django.contrib.auth.models import Group, User
from django.core.management.base import BaseCommand, CommandError

GROUP_NAMES = ["Managers", "Employees"]

class Command(BaseCommand):
    help = "Create the Managers and Employees groups, and optionally a demo user for each"
    def add_arguments(self, parser):
        parser.add_argument("--manager-username")
        parser.add_argument("--manager-password")
        parser.add_argument("--employee-username")
        parser.add_argument("--employee-password")

    def handle(self, *args, **options):
        groups = {}
        for name in GROUP_NAMES:
            group, created = Group.objects.get_or_create(name=name)
            groups[name] = group
            if created:
                self.stdout.write(self.style.SUCCESS(f"Created group: {name}"))
            else:
                self.stdout.write(f"Group already exists: {name}")
        self._create_demo_user(
            options["manager_username"], options["manager_password"], groups["Managers"], "manager"
        )
        self._create_demo_user(
            options["employee_username"], options["employee_password"], groups["Employees"], "employee"
        )

    def _create_demo_user(self, username, password, group, flag):
        if not username:
            return
        if not password:
            raise CommandError(f"--{flag}-password is required when --{flag}-username is set")
        user, created = User.objects.get_or_create(username=username)
        user.set_password(password)
        user.save()
        user.groups.add(group)
        action="Created" if created else "Updated"
        self.stdout.write(self.style.SUCCESS(f"{action} user '{username}' in group '{group.name}'"))
