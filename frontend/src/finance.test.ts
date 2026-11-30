import { expect, test } from 'vitest'
import { decimalRate, encodeValue, formatMoney } from './finance'

test('formats large INR values without floating point conversion', () => {
  expect(formatMoney('58949977.83')).toBe('₹5,89,49,977.83')
  expect(formatMoney('12178860553523733557.45')).toBe('₹1,21,78,86,05,53,52,37,33,557.45')
})
test('converts percentages and validates money', () => {
  expect(decimalRate('-0.0001')).toBe('-0.000001')
  expect(decimalRate('10')).toBe('0.10')
  expect(encodeValue('existing_savings_inr', '5,00,000.00')).toBe('500000.00')
  expect(() => encodeValue('existing_savings_inr', '1000000000.01')).toThrow()
})
