import CheckboxItem from "../CheckBoxItem/CheckBoxItem";
type FilterSectionProps = {
    title: string;
    options: string[];
};
function FilterSection({ title, options }: FilterSectionProps) {
    return (
        <div>
            <h3>{title}</h3>

            {options.map((option) => (
                <CheckboxItem
                    key={option}
                    label={option}
                />
            ))}
        </div>
    );
}
export default FilterSection;