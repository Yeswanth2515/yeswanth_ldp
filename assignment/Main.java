package designpatterns.assignment;

public class Main {

    public static void main(String[] args) {

        Sample tissueSample =
                SampleFactory.createSample(
                        "TISSUE",
                        "Human",
                        "ATCGGCTA"
                );

        tissueSample.displaySampleInfo();
        tissueSample.analyzeSequence();

        System.out.println();

        Sample bloodSample =
                SampleFactory.createSample(
                        "BLOOD",
                        "Human",
                        "GGCATCTA"
                );

        bloodSample.displaySampleInfo();
        bloodSample.analyzeSequence();

        System.out.println();

        Sample microbialSample =
                SampleFactory.createSample(
                        "MICROBIAL",
                        "Bacteria",
                        "ATGCCGTA"
                );

        microbialSample.displaySampleInfo();
        microbialSample.analyzeSequence();

        System.out.println();

        Sample environmentalSample =
                SampleFactory.createSample(
                        "ENVIRONMENTAL",
                        "Plant",
                        "CGTAGCTA"
                );

        environmentalSample.displaySampleInfo();
        environmentalSample.analyzeSequence();

        System.out.println();

        Sample geneticSample =
                SampleFactory.createSample(
                        "GENETIC",
                        "Fungus",
                        "TTAGGCAT"
                );

        geneticSample.displaySampleInfo();
        geneticSample.analyzeSequence();
    }
}