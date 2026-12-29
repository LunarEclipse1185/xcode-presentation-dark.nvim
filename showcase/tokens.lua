#!/usr/bin/env lua
-- tokens.lua: every token class a Lua code file can exhibit
-- TODO: extend with more stdlib calls
-- FIXME: nothing here is broken, it is a showcase
-- NOTE: compare against the truecolor reference

--[[
	block comment
	spanning multiple lines
]]

---@class Showcase.Tokens
---@field name string
---@field count integer
---@generic T
---@param self Showcase.Tokens
---@param value T
---@return Showcase.Tokens
---@enum Showcase.State
local State = { idle = 1, running = 2, done = 3 }

local M = {}

-- constants (Lua 5.4 attributes)
local PI <const> = 3.14159
local HANDLE <close> = setmetatable({}, {})

-- booleans and nil
local yes = true
local no = false
local nothing = nil

-- numbers: every flavor
local int = 42
local neg_int = -17
local float = 3.14159
local leading_dot = .5
local exponent = 1e-3
local exponent_signed = 1.0e+6
local hex = 0xDEADBEEF
local hex_float = 0x1p4
local separator = 1_000_000

-- strings: every flavor
local single = 'single quoted'
local double = "double quoted"
local escaped = "tab:\t newline:\n carriage:\r hex:\x41 dec:\65 quote:\" backslash:\\"
local unicode = "emoji:\u{1F600} accent:\u{00E9}"
local long = [[
long bracket string with "double" and 'single' quotes
]]
local long_level = [==[
raw long string, still has ]] inside
]==]
local formatted = string.format("%s:%d (%.2f%%)", double, int, 99.5)

-- operators and punctuation
local arithmetic = 1 + 2 - 3 * 4 / 5 % 6 ^ 7
local floor_div = 10 // 3
local concat = "a" .. "b" .. 'c' .. tostring(int)
local length = #double
local equal = (1 == 2)
local not_equal = (1 ~= 2)
local less, less_eq = 1 < 2, 1 <= 2
local greater, greater_eq = 2 > 1, 2 >= 1
local logic = true and true or false
local negation = not logic
local bitand, bitor, bitxor = 1 & 2, 1 | 2, 1 ~ 2
local shl, shr = 1 << 4, 16 >> 4
local ternary = logic and 1 or 2

-- functions: declaration, parameters, defaults, varargs
local function plain(a, b, ...)
	local captured = plain
	local n = select("#", ...)
	return a + b, n, captured
end

local anonymous = function(x)
	return x * 2
end

local function higher_order(fn)
	return function(...)
		return fn(...)
	end
end

-- tables, fields, and method syntax
local object = {
	name = "object",
	count = 0,
	nested = { a = 1, b = 2, ["weird key"] = true },
	[42] = "answer",
	[true] = "yes",
	inner = { deep = { value = 1 } },
}
function object:method(argument)
	self.count = self.count + (argument or 1)
	return self
end
local field = object.count
local bracketed = object["name"]
local chained = object.nested.deep.value
local call_result = object:method(2):method(3)

-- control flow
if object.count > 0 then
	object.count = object.count - 1
elseif object.count == 0 then
	object.count = 1
else
	object.count = -1
end

for index = 1, 10, 2 do
	object.count = object.count + index
end

for key, value in pairs(object) do
	print(key, value)
end

local counter = 0
while counter < 3 do
	counter = counter + 1
end

repeat
	counter = counter - 1
until counter <= 0

-- labels and goto
::retry::
if counter < 0 then
	goto retry
end

-- builtins, globals, and metatables
local kind = type(object)
local text = tostring(int)
local number = tonumber("42")
local unpacked = { table.unpack({ 1, 2, 3 }) }
_G.GLOBAL_CONSTANT = setmetatable({}, {
	__index = function(_, key)
		return key
	end,
	__newindex = function()
		error("read-only table")
	end,
	__call = function(self, ...)
		return self, select("#", ...)
	end,
	__tostring = function()
		return "<object>"
	end,
	__add = function(self, other)
		return self
	end,
	__eq = function()
		return true
	end,
})
local ok, err = pcall(plain, 1, 2)
local ok2, err2 = xpcall(plain, function(message)
	return message
end)
local upper = require("string").upper("showcase")
local hl = vim.api.nvim_set_hl
local value = package.config

-- self, varargs, and closures
local function variadic(...)
	local collected = { ... }
	local count = select("#", ...)
	local closure = function()
		return self, collected, count
	end
	return closure
end

return M
