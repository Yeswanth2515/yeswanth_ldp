package designpatterns.decorator.without_dp;

public class CricketKit {

    public String getDescription() {
        return "Basic Cricket Kit";
    }

    public double getCost() {
        return 5000.0;
    }

    public double getKitWithHelmetCost() {
        return 6500.0;
    }

    public double getKitWithGlovesCost() {
        return 6000.0;
    }

    public double getKitWithHelmetAndGlovesCost() {
        return 7500.0;
    }

    public double getKitWithHelmetGlovesAndThighGuardCost() {
        return 8300.0;
    }
}