package designpatterns.decorator.without_dp;

public class Main {

    public static void main(String[] args) {

        CricketKit kit = new CricketKit();

        System.out.println(kit.getDescription());
        System.out.println("Cost: Rs. " + kit.getCost());

        System.out.println(
                "Kit with helmet and gloves: Rs. "
                        + kit.getKitWithHelmetAndGlovesCost()
        );
    }
}