const SUPABASE_URL = (import.meta.env.VITE_SUPABASE_URL || '').replace(/\/$/, '')
const STORAGE_BUCKET = import.meta.env.VITE_SUPABASE_STORAGE_BUCKET || 'yantra-media'

const STORAGE_IMAGE_PATH = /^\/img\/(?:team|gallery)\//

export function mediaUrl(path) {
  if (!path || !SUPABASE_URL || !STORAGE_IMAGE_PATH.test(path)) return path
  const encodedPath = path.slice(1).split('/').map(encodeURIComponent).join('/')
  return `${SUPABASE_URL}/storage/v1/object/public/${encodeURIComponent(STORAGE_BUCKET)}/${encodedPath}`
}
