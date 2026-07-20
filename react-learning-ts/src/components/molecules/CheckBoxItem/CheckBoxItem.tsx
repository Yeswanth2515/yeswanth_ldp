type CheckboxItemProps = {
    label: string;
};
function CheckboxItem({ label }: CheckboxItemProps) {
    return (
        <div>
            <input type="checkbox" />
            <span>{label}</span>
        </div>
    );
}
export default CheckboxItem;
