import datetime

from employee import Employee
import employee_manager
from employee_manager import EmployeeManager


class StubRelationsManager:
    def __init__(self, leader_ids=None, team_members=None):
        self.leader_ids = leader_ids or set()
        self.team_members = team_members or {}

    def is_leader(self, employee):
        return employee.id in self.leader_ids

    def get_team_members(self, employee):
        return self.team_members.get(employee.id)


class SpyEmailSender:
    def __init__(self):
        self.sent_messages = []

    def send(self, name, message):
        self.sent_messages.append((name, message))


class FixedDate(datetime.date):
    @classmethod
    def today(cls):
        return cls(2018, 10, 10)


def test_calculates_salary_for_employee_who_is_not_team_leader(monkeypatch):
    monkeypatch.setattr(employee_manager.datetime, "date", FixedDate)
    employee = Employee(
        id=10,
        first_name="Alex",
        last_name="Worker",
        birth_date=datetime.date(1980, 1, 1),
        base_salary=1000,
        hire_date=datetime.date(1998, 10, 10),
    )
    manager = EmployeeManager(StubRelationsManager())

    salary = manager.calculate_salary(employee)

    assert salary == 3000


def test_calculates_salary_for_team_leader_with_three_members(monkeypatch):
    monkeypatch.setattr(employee_manager.datetime, "date", FixedDate)
    employee = Employee(
        id=20,
        first_name="Maria",
        last_name="Leader",
        birth_date=datetime.date(1985, 1, 1),
        base_salary=2000,
        hire_date=datetime.date(2008, 10, 10),
    )
    relations_manager = StubRelationsManager(
        leader_ids={employee.id},
        team_members={employee.id: [21, 22, 23]},
    )
    manager = EmployeeManager(relations_manager)

    salary = manager.calculate_salary(employee)

    assert salary == 3600


def test_salary_notification_uses_email_sender_with_correct_information(monkeypatch):
    monkeypatch.setattr(employee_manager.datetime, "date", FixedDate)
    employee = Employee(
        id=20,
        first_name="Maria",
        last_name="Leader",
        birth_date=datetime.date(1985, 1, 1),
        base_salary=2000,
        hire_date=datetime.date(2008, 10, 10),
    )
    relations_manager = StubRelationsManager(
        leader_ids={employee.id},
        team_members={employee.id: [21, 22, 23]},
    )
    email_sender = SpyEmailSender()
    manager = EmployeeManager(relations_manager, email_sender)

    manager.calculate_salary_and_send_email(employee)

    assert email_sender.sent_messages == [
        ("Maria Leader", "your salary: 3600 has been transferred to you.")
    ]
