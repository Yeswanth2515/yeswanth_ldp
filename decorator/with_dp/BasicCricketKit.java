package designpatterns.decorator.with_dp;

public class BasicCricketKit implements CricketKit {

    @Override
    public String getDescription() {
        return "Basic Cricket Kit";
    }

    @Override
    public double getCost() {
        return 5000.0;
    }
}