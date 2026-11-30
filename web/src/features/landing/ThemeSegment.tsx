import { useId, useRef, type KeyboardEvent } from 'react';
import { useTheme, type ThemeMode } from '../../app/ThemeProvider';
import { Icon, type IconName } from '../../components/Icon';
import { useI18n } from '../../i18n/I18nProvider';
import './themeSegment.css';

const OPTIONS: ReadonlyArray<{
  value: ThemeMode;
  icon: IconName;
  key: 'themeLight' | 'themeDark' | 'themeSystem';
}> = [
  { value: 'light', icon: 'sun', key: 'themeLight' },
  { value: 'dark', icon: 'moon', key: 'themeDark' },
  { value: 'system', icon: 'monitor', key: 'themeSystem' },
];

export interface ThemeSegmentProps {
  label?: string;
  compact?: boolean;
  className?: string;
}

export function ThemeSegment({ label, compact = false, className = '' }: ThemeSegmentProps) {
  const { t, direction } = useI18n();
  const { mode, setMode } = useTheme();
  const labelId = useId();
  const refs = useRef<Array<HTMLButtonElement | null>>([]);
  const index = Math.max(0, OPTIONS.findIndex(({ value }) => value === mode));
  const rtl = direction === 'rtl';

  const select = (next: number) => {
    const clamped = (next + OPTIONS.length) % OPTIONS.length;
    setMode(OPTIONS[clamped].value);
    refs.current[clamped]?.focus();
  };

  const onKeyDown = (event: KeyboardEvent<HTMLButtonElement>) => {
    const current = Math.max(0, refs.current.indexOf(event.currentTarget));
    const step = rtl ? -1 : 1;
    switch (event.key) {
      case 'ArrowLeft': select(current - step); break;
      case 'ArrowRight': select(current + step); break;
      case 'ArrowUp': select(current - 1); break;
      case 'ArrowDown': select(current + 1); break;
      case 'Home': select(0); break;
      case 'End': select(OPTIONS.length - 1); break;
      case ' ':
      case 'Enter': select(current); break;
      default: return;
    }
    event.preventDefault();
  };

  return (
    <div
      aria-labelledby={labelId}
      className={`theme-segment${compact ? ' theme-segment--compact' : ''}${className ? ` ${className}` : ''}`}
      data-index={index}
      role="radiogroup"
    >
      <span className="visually-hidden" id={labelId}>{label ?? t('themeChoice')}</span>
      <span aria-hidden="true" className="theme-segment__thumb" />
      {OPTIONS.map(({ value, icon, key }, i) => (
        <button
          aria-checked={mode === value}
          aria-label={t(key)}
          className="theme-segment__option"
          data-mode={value}
          key={value}
          onClick={() => select(i)}
          onKeyDown={onKeyDown}
          ref={(node) => { refs.current[i] = node; }}
          role="radio"
          tabIndex={mode === value ? 0 : -1}
          type="button"
        >
          <Icon name={icon} size={16} />
          <span aria-hidden="true" className="theme-segment__label">{t(key)}</span>
        </button>
      ))}
    </div>
  );
}