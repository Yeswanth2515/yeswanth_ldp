package notification;

import model.Patient;

public interface NotificationChannel {
    void send(Patient patient, String message);
}