import { type Ref, watch } from "vue";

/**
 * The `closeAutoFocus` of a dialog opened without a reka-ui trigger: the focus goes back, the page stays where it is.
 * reka-ui returns it by a plain `focus()`, which scrolls. Safari gives a pressed button no focus, so what had it is
 * `<main>`, and at the top of a page a phone jumped down by the height of its header.
 */
export function useReturnFocus(open: Ref<boolean>): (event: Event) => void {
  let opener: Element | null = null;
  // Before the dialog renders: a field inside may take the focus as it mounts.
  watch(
    open,
    (isOpen) => {
      if (isOpen) opener = document.activeElement;
    },
    { immediate: true },
  );
  return (event) => {
    // The page has a better place for it.
    if (event.defaultPrevented) return;
    event.preventDefault();
    if (opener instanceof HTMLElement) opener.focus({ preventScroll: true });
    opener = null;
  };
}
