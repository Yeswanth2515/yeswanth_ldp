package designpatterns.decorator.with_dp;

public class Main {

    public static void main(String[] args) {

        CricketKit kit = new BasicCricketKit();

        kit = new HelmetDecorator(kit);

        kit = new GlovesDecorator(kit);

        kit = new ThighGuardDecorator(kit);  

        System.out.println("Kit: " + kit.getDescription());
        System.out.println("Total Cost: Rs. " + kit.getCost());
    }
}

                                            