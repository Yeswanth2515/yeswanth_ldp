package designpatterns.decorator.with_dp;

public class ThighGuardDecorator extends CricketKitDecorator {

    public ThighGuardDecorator(CricketKit cricketKit) {
        super(cricketKit);
    }

    @Override
    public String getDescription() {
        return cricketKit.getDescription() + ", Thigh Guard";
    }

    @Override
    public double getCost() {
        return cricketKit.getCost() + 800.0;
    }
}