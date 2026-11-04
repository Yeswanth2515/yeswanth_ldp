package oops;
// ==========================================
// INTERFACE
// ==========================================

interface Payment {

    void pay();
}


// ==========================================
// IMPLEMENTATION 1
// ==========================================

class UPIPayment implements Payment {

    @Override
    public void pay() {

        System.out.println(
            "Payment using UPI"
        );
    }
}


// ==========================================
// IMPLEMENTATION 2
// ==========================================

class CardPayment implements Payment {

    @Override
    public void pay() {

        System.out.println(
            "Payment using Card"
        );
    }
}


// ==========================================
// MAIN CLASS
// ==========================================

public class InterfaceDemo {

    public static void main(String[] args) {

        Payment payment1 =
                new UPIPayment();

        Payment payment2 =
                new CardPayment();


        payment1.pay();

        payment2.pay();
    }
}