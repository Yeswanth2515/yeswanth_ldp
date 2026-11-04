package designpatterns.assignment;


public class SampleFactory {

    public static Sample createSample(
            String sampleType,
            String speciesName,
            String sequencedData) {

        if (sampleType == null) {
            throw new IllegalArgumentException(
                    "Sample type cannot be null"
            );
        }

        switch (sampleType.toUpperCase()) {

            case "TISSUE":
                return new TissueSample(
                        speciesName,
                        sequencedData
                );

            case "BLOOD":
                return new BloodSample(
                        speciesName,
                        sequencedData
                );

            case "MICROBIAL":
                return new MicrobialCultureSample(
                        speciesName,
                        sequencedData
                );

            case "ENVIRONMENTAL":
                return new EnvironmentalSample(
                        speciesName,
                        sequencedData
                );

            case "GENETIC":
                return new GeneticMaterialSample(
                        speciesName,
                        sequencedData
                );

            default:
                throw new IllegalArgumentException(
                        "Unknown sample type: " + sampleType
                );
        }
    }
}