import { Select } from "@base-ui/react/select";
import { useRef, type KeyboardEvent } from "react";
import { buttonClass } from "../../atoms/Button/Button";
import type { ButtonGroupProps } from "./ButtonGroup";
import { openOnRelease, useHoverOpen } from "./ButtonGroup.hook";
import { ButtonGroupList } from "./ButtonGroupList";
import { ButtonGroupSurface } from "./ButtonGroupSurface";

/** Base UI solo recorre las opciones con ↑ y ↓: en horizontal faltan ← y →. */
function moveSideways({ key, currentTarget }: KeyboardEvent) {
  const option = currentTarget.querySelector(":focus");
  const next = { ArrowLeft: option?.previousElementSibling, ArrowRight: option?.nextElementSibling }[key];
  if (next instanceof HTMLElement) next.focus();
}

/** El grupo cerrado: un botón que lo abre, con la opción elegida sobre él. */
export function ButtonGroupSelect<Value extends string>({
  options,
  value,
  onValueChange,
  keepOpen,
  openOnHover,
  orientation,
  size,
  variant,
  iconOnly,
  className,
  disabled,
  ...props
}: Omit<ButtonGroupProps<Value>, "collapsed">) {
  const { open, setOpen, justHovered, trigger, popup } = useHoverOpen(openOnHover);
  const triggerRef = useRef<HTMLButtonElement>(null);
  const listRef = useRef<HTMLDivElement>(null);
  const selected = options.find((option) => option.value === value);

  return (
    <Select.Root
      items={options}
      value={value}
      onValueChange={(next) => next !== null && onValueChange?.(next)}
      open={open}
      onOpenChange={(next, { reason }) => {
        if (keepOpen && reason === "item-press") return;
        if (justHovered() && reason === "trigger-press") return;
        setOpen(next);
      }}
      disabled={disabled}
      modal={false}
      highlightItemOnHover={false}
    >
      <Select.Trigger
        {...props}
        {...trigger}
        {...openOnRelease}
        ref={triggerRef}
        data-size={size}
        className={buttonClass({ className, variant, iconOnly })}
      >
        {!iconOnly && selected?.icon}
        <Select.Value {...(iconOnly && { role: "img", "aria-label": selected?.label })}>
          {iconOnly ? selected?.icon : selected?.label}
        </Select.Value>
      </Select.Trigger>
      <Select.Portal>
        <Select.Positioner>
          <Select.Popup
            {...popup}
            onKeyDown={orientation === "vertical" ? undefined : moveSideways}
            render={(props, state) => (
              <ButtonGroupSurface {...props} state={state} trigger={triggerRef} list={listRef} />
            )}
          >
            <Select.List
              ref={listRef}
              render={<ButtonGroupList floating orientation={orientation} size={size} variant={variant} />}
            >
              {options.map((option) => (
                <Select.Item
                  key={option.value}
                  value={option.value}
                  label={option.label}
                  aria-label={iconOnly ? option.label : undefined}
                  className={buttonClass({ variant, iconOnly })}
                >
                  {!iconOnly && option.icon}
                  <Select.ItemText render={<span />}>
                    {iconOnly ? option.icon : option.label}
                  </Select.ItemText>
                </Select.Item>
              ))}
            </Select.List>
          </Select.Popup>
        </Select.Positioner>
      </Select.Portal>
    </Select.Root>
  );
}
