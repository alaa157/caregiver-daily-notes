import { useEffect, useId, useLayoutEffect, useRef, useState, type KeyboardEvent } from 'react';
import { useTheme, type ThemeMode } from '../app/ThemeProvider';
import { useI18n } from '../i18n/I18nProvider';
import { Icon, type IconName } from './Icon';
import './themeMenuButton.css';

const OPTIONS: ReadonlyArray<{
  value: ThemeMode;
  icon: IconName;
  key: 'themeLight' | 'themeDark' | 'themeSystem';
}> = [
  { value: 'light', icon: 'sun', key: 'themeLight' },
  { value: 'dark', icon: 'moon', key: 'themeDark' },
  { value: 'system', icon: 'monitor', key: 'themeSystem' },
];

/** Keeps the popover this far from the viewport edge when choosing its anchor side. */
const VIEWPORT_MARGIN = 8;

type Align = 'end' | 'start';

export interface ThemeMenuButtonProps {
  className?: string;
}

/**
 * One compact icon button that opens a three-choice theme menu. It is the only
 * theme selector in the app chrome (landing header, public shell and dashboard
 * top bar) and reads/writes the mode exclusively through `useTheme()`.
 */
export function ThemeMenuButton({ className = '' }: ThemeMenuButtonProps) {
  const { t, direction } = useI18n();
  const { mode, setMode } = useTheme();
  const [open, setOpen] = useState(false);
  const [align, setAlign] = useState<Align>('end');
  const menuId = useId();
  const rootRef = useRef<HTMLDivElement>(null);
  const triggerRef = useRef<HTMLButtonElement>(null);
  const menuRef = useRef<HTMLDivElement>(null);
  const itemRefs = useRef<Array<HTMLButtonElement | null>>([]);
  const activeIndex = Math.max(0, OPTIONS.findIndex(({ value }) => value === mode));
  const current = OPTIONS[activeIndex];

  const openMenu = () => {
    setAlign('end');
    setOpen(true);
  };

  const closeMenu = (restoreFocus: boolean) => {
    setOpen(false);
    if (restoreFocus) triggerRef.current?.focus();
  };

  const choose = (value: ThemeMode) => {
    setMode(value);
    closeMenu(true);
  };

  // Place the popover, then move focus onto the active choice. The popover is
  // anchored to the trigger's inline-end edge; if that would clip it (the
  // trigger can sit anywhere in a wrapping toolbar) it anchors to the start edge.
  useLayoutEffect(() => {
    if (!open) return;
    const menu = menuRef.current;
    const trigger = triggerRef.current;
    if (menu && trigger) {
      const { width } = menu.getBoundingClientRect();
      if (width > 0) {
        const anchor = trigger.getBoundingClientRect();
        const viewport = document.documentElement.clientWidth;
        const rtl = direction === 'rtl';
        const fits = (left: number) => left >= VIEWPORT_MARGIN && left + width <= viewport - VIEWPORT_MARGIN;
        const endLeft = rtl ? anchor.left : anchor.right - width;
        const startLeft = rtl ? anchor.right - width : anchor.left;
        const next: Align = !fits(endLeft) && fits(startLeft) ? 'start' : 'end';
        setAlign((previous) => (previous === next ? previous : next));
      }
    }
    itemRefs.current[activeIndex]?.focus({ preventScroll: true });
    // Only run when the menu opens; choosing a mode closes it again.
  }, [open]);

  useEffect(() => {
    if (!open) return;
    const onPointerDown = (event: PointerEvent) => {
      if (!rootRef.current?.contains(event.target as Node)) setOpen(false);
    };
    const onResize = () => setOpen(false);
    document.addEventListener('pointerdown', onPointerDown);
    window.addEventListener('resize', onResize);
    return () => {
      document.removeEventListener('pointerdown', onPointerDown);
      window.removeEventListener('resize', onResize);
    };
  }, [open]);

  const onTriggerKeyDown = (event: KeyboardEvent<HTMLButtonElement>) => {
    if (event.key !== 'ArrowDown' && event.key !== 'ArrowUp') return;
    event.preventDefault();
    if (!open) openMenu();
  };

  const onMenuKeyDown = (event: KeyboardEvent<HTMLDivElement>) => {
    const focused = itemRefs.current.indexOf(document.activeElement as HTMLButtonElement);
    const move = (index: number) => itemRefs.current[(index + OPTIONS.length) % OPTIONS.length]?.focus();
    switch (event.key) {
      case 'ArrowDown': move(focused + 1); break;
      case 'ArrowUp': move(focused < 0 ? OPTIONS.length - 1 : focused - 1); break;
      case 'Home': move(0); break;
      case 'End': move(OPTIONS.length - 1); break;
      case 'Escape':
        // Keep page-level Escape handlers (e.g. the landing mobile nav) from also firing.
        event.stopPropagation();
        closeMenu(true);
        break;
      case 'Tab':
        // Return to the trigger first so Tab/Shift+Tab continue from it.
        closeMenu(true);
        return;
      default: return;
    }
    event.preventDefault();
  };

  return (
    <div
      className={`theme-menu${className ? ` ${className}` : ''}`}
      onBlur={(event) => {
        // Only react to focus landing on another element: a null relatedTarget
        // (e.g. Safari not focusing buttons on click) is handled by the pointer
        // listener, and closing here would make the trigger toggle reopen.
        const next = event.relatedTarget as Node | null;
        if (open && next && !rootRef.current?.contains(next)) setOpen(false);
      }}
      ref={rootRef}
    >
      <button
        aria-controls={open ? menuId : undefined}
        aria-expanded={open}
        aria-haspopup="menu"
        aria-label={t('appearance')}
        className="theme-menu__trigger"
        data-mode={mode}
        onClick={() => (open ? closeMenu(false) : openMenu())}
        onKeyDown={onTriggerKeyDown}
        ref={triggerRef}
        title={t('appearance')}
        type="button"
      >
        <Icon name={current.icon} size={20} />
      </button>
      {open && (
        <div
          aria-label={t('themeChoice')}
          className="theme-menu__popover"
          data-align={align}
          id={menuId}
          onKeyDown={onMenuKeyDown}
          ref={menuRef}
          role="menu"
          tabIndex={-1}
        >
          {OPTIONS.map(({ value, icon, key }, index) => (
            <button
              aria-checked={mode === value}
              className="theme-menu__item"
              data-mode={value}
              key={value}
              onClick={() => choose(value)}
              ref={(node) => { itemRefs.current[index] = node; }}
              role="menuitemradio"
              tabIndex={-1}
              type="button"
            >
              <Icon name={icon} size={18} />
              <span className="theme-menu__label">{t(key)}</span>
              <Icon className="theme-menu__check" name="check" size={16} />
            </button>
          ))}
        </div>
      )}
    </div>
  );
}
