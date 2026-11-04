package notification;

import model.Patient;

public class EmailNotification implements NotificationChannel {
    @Override
    public void send(Patient patient, String message) {
        System.out.println("Email sent to " + patient.getEmail());
        System.out.println("Message: " + message);
    }
}