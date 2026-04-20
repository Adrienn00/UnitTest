import datetime

from relations_manager import RelationsManager


def find_employee_by_name(employees, first_name, last_name):
    return next(
        (
            employee
            for employee in employees
            if employee.first_name == first_name and employee.last_name == last_name
        ),
        None,
    )


def test_john_doe_is_team_leader_with_expected_birthdate():
    relations_manager = RelationsManager()

    john_doe = find_employee_by_name(relations_manager.get_all_employees(), "John", "Doe")

    assert john_doe is not None
    assert john_doe.birth_date == datetime.date(1970, 1, 31)
    assert relations_manager.is_leader(john_doe)


def test_john_doe_team_members_are_myrta_torkelson_and_jettie_lynch():
    relations_manager = RelationsManager()
    employees = relations_manager.get_all_employees()
    john_doe = find_employee_by_name(employees, "John", "Doe")
    member_ids = relations_manager.get_team_members(john_doe)

    member_names = {
        (employee.first_name, employee.last_name)
        for employee in employees
        if employee.id in member_ids
    }

    assert member_names == {("Myrta", "Torkelson"), ("Jettie", "Lynch")}


def test_tomas_andre_is_not_john_doe_team_member():
    relations_manager = RelationsManager()
    employees = relations_manager.get_all_employees()
    john_doe = find_employee_by_name(employees, "John", "Doe")
    tomas_andre = find_employee_by_name(employees, "Tomas", "Andre")

    assert tomas_andre.id not in relations_manager.get_team_members(john_doe)


def test_gretchen_watford_base_salary_is_4000():
    relations_manager = RelationsManager()

    gretchen_watford = find_employee_by_name(
        relations_manager.get_all_employees(), "Gretchen", "Watford"
    )

    assert gretchen_watford is not None
    assert gretchen_watford.base_salary == 4000


def test_tomas_andre_is_not_team_leader_and_has_no_team_members():
    relations_manager = RelationsManager()
    tomas_andre = find_employee_by_name(
        relations_manager.get_all_employees(), "Tomas", "Andre"
    )

    assert not relations_manager.is_leader(tomas_andre)
    assert relations_manager.get_team_members(tomas_andre) is None


def test_jude_overcash_is_not_stored_in_database():
    relations_manager = RelationsManager()

    jude_overcash = find_employee_by_name(
        relations_manager.get_all_employees(), "Jude", "Overcash"
    )

    assert jude_overcash is None
