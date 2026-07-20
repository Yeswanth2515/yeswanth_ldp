import FilterSection from "../../molecules/FilterSection/FilterSection";

function Filter() {
    return (
        <div>
            <h2>Filters</h2>
            <FilterSection
                title="Status"
                options={[
                    "All Status",
                    "Clear",
                    "Consider",
                ]}
            />
            <FilterSection
                title="Adjudication"
                options={[
                    "All",
                    "Engaged",
                    "Pre adverse action",
                ]}
            />
        </div>
    );
}
export default Filter;