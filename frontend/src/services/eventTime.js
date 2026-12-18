const INDIA_TIME_ZONE = 'Asia/Kolkata'
const HAS_TIME_ZONE = /(?:Z|[+-]\d{2}:\d{2})$/i

export function eventInstant(value) {
  if (typeof value !== 'string') return new Date(value)
  return new Date(HAS_TIME_ZONE.test(value) ? value : `${value}Z`)
}

export function istDateKey(value) {
  const date = value instanceof Date ? value : eventInstant(value)
  const parts = new Intl.DateTimeFormat('en-CA', {
    timeZone: INDIA_TIME_ZONE,
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
  }).formatToParts(date)
  const fields = Object.fromEntries(parts.map(({ type, value: part }) => [type, part]))
  return `${fields.year}-${fields.month}-${fields.day}`
}

export function eventPhase(event, now = Date.now()) {
  const start = eventInstant(event.date)
  const startDay = istDateKey(start)
  const today = istDateKey(new Date(now))
  if (startDay < today) return 'past'
  if (startDay > today) return 'upcoming'
  return now >= start.getTime() ? 'live' : 'upcoming'
}

export function compareEventDates(first, second) {
  return eventInstant(first.date).getTime() - eventInstant(second.date).getTime()
}
