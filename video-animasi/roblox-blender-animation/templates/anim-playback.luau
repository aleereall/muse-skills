--[[
	AnimPlayback — memuat dan memutar satu set animasi untuk satu NPC.

	Kenapa modul terpisah: NpcController tidak perlu tahu soal AnimationTrack,
	fade, priority, atau marker. Ia cuma bilang "sekarang waktunya wave".

	Contoh pemakaian:

		local AnimPlayback = require(script.Parent.AnimPlayback)
		local anim = AnimPlayback.new(humanoid, {
			Idle = { ids = { "rbxassetid://1", "rbxassetid://2" }, looped = true, priority = "Idle" },
			Walk = { ids = { "rbxassetid://3" }, looped = true, priority = "Movement" },
			Wave = { ids = { "rbxassetid://4" }, looped = false, priority = "Action" },
		})

		anim:playOnce("Wave")            -- block sampai selesai
		anim:onMarker("Wave", "Clap", function() ... end)

	Catatan penting:
	  * Buat Animator di server kalau NPC-nya server-owned. Kalau animasi hanya
	    diputar di client, pemain lain tidak melihatnya.
	  * Track harus dibuat SEKALI di awal, bukan tiap kali mau main. LoadAnimation
	    yang dipanggil berulang itu bocor lambat laun.
--]]

local AnimPlayback = {}
AnimPlayback.__index = AnimPlayback

-- Priority harus eksplisit per animasi. Tabel lengkapnya di
-- ../references/06-roblox-runtime.md.
local PRIORITIES = {
	Idle = Enum.AnimationPriority.Idle,
	Movement = Enum.AnimationPriority.Movement,
	Action = Enum.AnimationPriority.Action,
	Action2 = Enum.AnimationPriority.Action2,
	Action3 = Enum.AnimationPriority.Action3,
	Action4 = Enum.AnimationPriority.Action4,
}

local function getAnimator(humanoid)
	local animator = humanoid:FindFirstChildOfClass("Animator")
	if not animator then
		animator = Instance.new("Animator")
		animator.Parent = humanoid
	end
	return animator
end

local function buildTrack(animator, assetId, spec)
	local animation = Instance.new("Animation")
	animation.Name = spec.name or "Animation"
	animation.AnimationId = assetId

	local ok, track = pcall(function()
		return animator:LoadAnimation(animation)
	end)

	if not ok then
		warn(string.format("[AnimPlayback] gagal memuat %s: %s", assetId, tostring(track)))
		return nil
	end

	track.Priority = PRIORITIES[spec.priority or "Action"] or Enum.AnimationPriority.Action
	track.Looped = spec.looped == true
	return track
end

-- spec: { [nama] = { ids = {...}, looped = bool, priority = "Idle"|"Movement"|"Action"... } }
function AnimPlayback.new(humanoid, spec)
	local self = setmetatable({}, AnimPlayback)

	self.humanoid = humanoid
	self.animator = getAnimator(humanoid)
	self.tracks = {}
	self.current = {}
	self.markerConnections = {}
	self.interrupted = {}

	for stateName, stateSpec in pairs(spec) do
		local ids = stateSpec.ids or {}
		local list = {}

		for index, assetId in ipairs(ids) do
			if type(assetId) == "string" and assetId ~= "" then
				local trackSpec = {
					name = string.format("%s_%d", stateName, index),
					looped = stateSpec.looped,
					priority = stateSpec.priority,
				}
				local track = buildTrack(self.animator, assetId, trackSpec)
				if track then
					table.insert(list, track)
				end
			end
		end

		if #list > 0 then
			self.tracks[stateName] = list
		end
	end

	return self
end

-- Putar satu state. Kalau ada beberapa varian, pilih acak (kecuali variantIndex).
function AnimPlayback:play(stateName, fadeTime, variantIndex)
	local list = self.tracks[stateName]
	if not list then
		return nil
	end

	local running = self.current[stateName]
	if running and running.IsPlaying then
		return running
	end

	local track = variantIndex and list[((variantIndex - 1) % #list) + 1] or list[math.random(#list)]
	track:Play(fadeTime or 0.2)
	self.current[stateName] = track
	return track
end

function AnimPlayback:stop(stateName, fadeTime)
	local track = self.current[stateName]
	if track and track.IsPlaying then
		-- Ditandai supaya playOnce tahu animasi ini dihentikan orang lain, bukan
		-- selesai sendiri. `Ended` menyala di kedua kasus.
		self.interrupted[track] = true
		track:Stop(fadeTime or 0.2)
	end
	self.current[stateName] = nil
end

function AnimPlayback:stopAll(fadeTime)
	local names = {}
	for stateName in pairs(self.current) do
		table.insert(names, stateName)
	end
	for _, stateName in ipairs(names) do
		self:stop(stateName, fadeTime)
	end
end

-- Putar sekali lalu tunggu selesai. Dipakai untuk wave, emote, gestur.
-- Mengembalikan true hanya kalau animasinya berjalan sampai akhir sendiri.
--
-- Soal event: `Stopped` TIDAK deprecated (yang deprecated itu `KeyframeReached`).
-- `Ended` dipakai di sini karena ia menandai track selesai memengaruhi karakter,
-- termasuk setelah fade. Masalahnya `Ended` juga menyala kalau track dihentikan
-- orang lain lewat `:Stop()`, jadi `stop()` menandainya di `self.interrupted`.
--
-- Ada batas waktu: kalau asset gagal dimuat atau track tidak pernah selesai,
-- tanpa deadline task ini menggantung selamanya dan NPC terlihat "beku".
function AnimPlayback:playOnce(stateName, fadeTime)
	local list = self.tracks[stateName]
	if not list then
		return false
	end

	-- Diperiksa SEBELUM memutar: kalau tidak, animasinya sudah jalan sementara
	-- fungsi ini mengembalikan false.
	for _, candidate in ipairs(list) do
		if candidate.Looped then
			warn(string.format("[AnimPlayback] %s looped, playOnce diabaikan", stateName))
			return false
		end
	end

	local track = self:play(stateName, fadeTime)
	if not track then
		return false
	end

	self.interrupted[track] = nil

	local finished = false
	local connection = track.Ended:Connect(function()
		finished = true
	end)

	local deadline = os.clock() + math.max(track.Length, 0.1) + 1
	while not finished and os.clock() < deadline do
		task.wait(0.05)
	end

	connection:Disconnect()
	return finished and not self.interrupted[track]
end

-- Marker dibuat di Animation Editor (Edit Animation Events), bukan di Blender.
-- Nama marker harus sama persis; kalau beda, callback tidak pernah dipanggil.
function AnimPlayback:onMarker(stateName, markerName, callback)
	local list = self.tracks[stateName]
	if not list then
		return nil
	end

	local connections = {}
	for _, track in ipairs(list) do
		local connection = track:GetMarkerReachedSignal(markerName):Connect(callback)
		table.insert(connections, connection)
		table.insert(self.markerConnections, connection)
	end

	return connections
end

function AnimPlayback:isPlaying(stateName)
	local track = self.current[stateName]
	return track ~= nil and track.IsPlaying
end

function AnimPlayback:destroy()
	self:stopAll(0)
	for _, connection in ipairs(self.markerConnections) do
		connection:Disconnect()
	end
	self.markerConnections = {}
	self.interrupted = {}
	self.tracks = {}
	self.current = {}
end

return AnimPlayback
