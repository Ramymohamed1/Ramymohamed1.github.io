/**
 * Screenshot sizes. Every project with a live build ships two captures: a
 * 1600x1000 desktop frame and a 780 px-wide phone frame, plus an 800 px card
 * variant of the desktop frame so the work list does not download full-size
 * screenshots for a 416 px column.
 */
export const DESKTOP_SHOT = { width: 1600, height: 1000 } as const;
export const CARD_SHOT = { width: 800, height: 500 } as const;

/** `/shots/store-x-desktop.webp` -> `/shots/store-x-desktop-card.webp` */
export function cardVariant(file: string): string {
  return file.replace(/\.webp$/, '-card.webp');
}
