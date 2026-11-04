package notification;

import model.Patient;

public class SmsNotification implements NotificationChannel {
    @Override
    public void send(Patient patient, String message) {
        System.out.println("SMS sent to " + patient.getPhone());
        System.out.println("Message: " + message);
    }
}