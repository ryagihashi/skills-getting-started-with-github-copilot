def test_get_activities_returns_activity_details(client, activities):
    # Arrange
    expected_activities = activities

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert response.json() == expected_activities


def test_signup_adds_participant(client, activities):
    # Arrange
    activity = "Chess Club"
    email = "student@mergington.edu"

    # Act
    response = client.post(f"/activities/{activity}/signup", params={"email": email})

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": f"Signed up {email} for {activity}"}
    assert email in activities[activity]["participants"]


def test_signup_rejects_duplicate_participant(client, activities):
    # Arrange
    activity = "Chess Club"
    email = activities[activity]["participants"][0]
    original_participants = activities[activity]["participants"].copy()

    # Act
    response = client.post(f"/activities/{activity}/signup", params={"email": email})

    # Assert
    assert response.status_code == 400
    assert response.json() == {
        "detail": "Student is already signed up for this activity"
    }
    assert activities[activity]["participants"] == original_participants


def test_signup_rejects_unknown_activity(client, activities):
    # Arrange
    activity = "Unknown Activity"
    email = "student@mergington.edu"
    original_activities = activities.copy()

    # Act
    response = client.post(f"/activities/{activity}/signup", params={"email": email})

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Activity not found"}
    assert activities == original_activities


def test_unregister_removes_participant(client, activities):
    # Arrange
    activity = "Chess Club"
    email = activities[activity]["participants"][0]

    # Act
    response = client.delete(
        f"/activities/{activity}/participants", params={"email": email}
    )

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": f"Unregistered {email} from {activity}"}
    assert email not in activities[activity]["participants"]


def test_unregister_rejects_unregistered_participant(client, activities):
    # Arrange
    activity = "Chess Club"
    email = "missing@mergington.edu"
    original_participants = activities[activity]["participants"].copy()

    # Act
    response = client.delete(
        f"/activities/{activity}/participants", params={"email": email}
    )

    # Assert
    assert response.status_code == 404
    assert response.json() == {
        "detail": "Student is not signed up for this activity"
    }
    assert activities[activity]["participants"] == original_participants


def test_unregister_rejects_unknown_activity(client, activities):
    # Arrange
    activity = "Unknown Activity"
    email = "student@mergington.edu"
    original_activities = activities.copy()

    # Act
    response = client.delete(
        f"/activities/{activity}/participants", params={"email": email}
    )

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Activity not found"}
    assert activities == original_activities
