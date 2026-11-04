package oops;
class BankAccount {

    // Private data
    private String accountHolder;
    private double balance;


    // Constructor

    BankAccount(
        String accountHolder,
        double balance
    ) {

        this.accountHolder =
                accountHolder;

        if (balance >= 0) {

            this.balance = balance;

        } else {

            this.balance = 0;
        }
    }


    // Getter

    public String getAccountHolder() {

        return accountHolder;
    }


    // Getter

    public double getBalance() {

        return balance;
    }


    // Setter

    public void setAccountHolder(
        String accountHolder
    ) {

        this.accountHolder =
                accountHolder;
    }


    // Controlled modification

    public void deposit(double amount) {

        if (amount > 0) {

            balance += amount;

            System.out.println(
                "Deposited: " + amount
            );

        } else {

            System.out.println(
                "Invalid deposit amount"
            );
        }
    }


    // Controlled modification

    public void withdraw(double amount) {

        if (amount > 0 &&
            amount <= balance) {

            balance -= amount;

            System.out.println(
                "Withdrawn: " + amount
            );

        } else {

            System.out.println(
                "Invalid withdrawal"
            );
        }
    }
}


public class EncapsulationDemo {

    public static void main(String[] args) {

        BankAccount account =
            new BankAccount(
                "Yeswanth",
                10000
            );


        System.out.println(
            "Account Holder: "
            + account.getAccountHolder()
        );

        System.out.println(
            "Initial Balance: "
            + account.getBalance()
        );


        account.deposit(5000);

        account.withdraw(3000);


        System.out.println(
            "Final Balance: "
            + account.getBalance()
        );

    }
}