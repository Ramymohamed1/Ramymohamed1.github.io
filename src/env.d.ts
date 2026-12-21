/// <reference types="astro/client" />

/**
 * Build-time switches. Both are unset by default: no analytics, no third-party
 * request. Set them in the shell or in the deploy workflow when you want the
 * slot filled.
 */
interface ImportMetaEnv {
  readonly PUBLIC_ANALYTICS_SRC?: string;
  readonly PUBLIC_ANALYTICS_DOMAIN?: string;
}
