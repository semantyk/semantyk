"use client";

import { Select as SelectPrimitive } from "@base-ui/react/select";
import { IconCheck, IconChevronDown } from "@tabler/icons-react";
import { cn } from "@/ux/previous/lib/utils";
import { buttonVariants } from "./Button";

const selectIcon =
  "[&_svg]:size-4 [&_svg]:[stroke-width:var(--stroke-md)] [&_svg_*]:[vector-effect:non-scaling-stroke]";

export const Select = SelectPrimitive.Root;
export const SelectValue = SelectPrimitive.Value;

export function SelectTrigger({
  className,
  children,
  ...props
}: SelectPrimitive.Trigger.Props) {
  return (
    <SelectPrimitive.Trigger
      data-slot="select-trigger"
      className={cn(
        buttonVariants({ variant: "outline" }),
        "h-auto w-fit gap-2 px-3 font-semibold [&_svg]:text-muted-foreground",
        selectIcon,
        className,
      )}
      {...props}
    >
      {children}
      <SelectPrimitive.Icon>
        <IconChevronDown aria-hidden />
      </SelectPrimitive.Icon>
    </SelectPrimitive.Trigger>
  );
}

export function SelectContent({
  className,
  children,
  sideOffset = 0,
  alignItemWithTrigger = true,
  ...props
}: SelectPrimitive.Popup.Props &
  Pick<
    SelectPrimitive.Positioner.Props,
    "sideOffset" | "alignItemWithTrigger"
  >) {
  return (
    <SelectPrimitive.Portal>
      <SelectPrimitive.Positioner
        sideOffset={sideOffset}
        alignItemWithTrigger={alignItemWithTrigger}
        className="z-50"
      >
        <SelectPrimitive.Popup
          data-slot="select-content"
          className={cn(
            "w-fit min-w-(--anchor-width) overflow-hidden rounded-md [corner-shape:squircle] border border-border bg-card p-1 text-foreground shadow-md",
            className,
          )}
          {...props}
        >
          <SelectPrimitive.List
            className={cn(
              "outline-none",
              !alignItemWithTrigger &&
                "max-h-(--control-menu-max) overflow-y-auto",
            )}
          >
            {children}
          </SelectPrimitive.List>
        </SelectPrimitive.Popup>
      </SelectPrimitive.Positioner>
    </SelectPrimitive.Portal>
  );
}

export function SelectItem({
  className,
  children,
  ...props
}: SelectPrimitive.Item.Props) {
  return (
    <SelectPrimitive.Item
      data-slot="select-item"
      className={cn(
        "relative flex w-full cursor-default items-center rounded-md [corner-shape:squircle] py-2 pr-(--control-trailing) pl-3 text-s font-normal outline-none select-none data-disabled:pointer-events-none data-disabled:opacity-50 data-highlighted:bg-accent data-highlighted:text-accent-foreground data-selected:font-semibold",
        className,
      )}
      {...props}
    >
      <SelectPrimitive.ItemText>{children}</SelectPrimitive.ItemText>
      <SelectPrimitive.ItemIndicator
        data-slot="select-indicator"
        className={cn(
          "absolute right-3 flex size-4 items-center justify-center",
          selectIcon,
        )}
      >
        <IconCheck aria-hidden />
      </SelectPrimitive.ItemIndicator>
    </SelectPrimitive.Item>
  );
}
