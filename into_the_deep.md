We know the packets within iAP frames that are being sent for init but need raw USB so going into USB daemon now ;)

Bens-iPhone:~ mobile% ps aux | grep accessory
_accessoryupdater 17879   0.0  0.0        0      0   ??  ?s    2:15PM   0:00.00 /System/Library/PrivateFrameworks/MobileAccessoryUpdater.framework/XPCServices/UARPUpdaterServiceUSBPD.xpc/UARPUpdaterServiceUSBPD
_accessoryupdater 17583   0.0  0.0        0      0   ??  ?s    2:14PM   0:00.00 /System/Library/PrivateFrameworks/MobileAccessoryUpdater.framework/Support/accessoryupdaterd 120
mobile           17126   0.0  0.0        0      0   ??  ?s    2:12PM   0:00.00 /System/Library/PrivateFrameworks/CoreAccessories.framework/Support/accessoryd
mobile           17926   0.0  0.0        0      0 s002  ?+    2:23PM   0:00.00 grep accessory

frida -R accessoryd

```js
Process.enumerateModules().forEach(function (m) {
    if (m.name.indexOf("Accessory") >= 0 ||
        m.name.indexOf("USB") >= 0 ||
        m.name.indexOf("IO") >= 0) {
        console.log(m.name, m.base);
    }
});
IOMobileFramebuffer 0x1fd304000
IOKit 0x1db3b2000
IOSurface 0x1f114a000
ImageIO 0x1d8721000
IOSurfaceAccelerator 0x232ad0000
IOAccelerator 0x20127d000
libIOReport.dylib 0x232b9d000
IO80211 0x232cc1000
TextureIO 0x217350000
IOKit 0x241461000
ExternalAccessory 0x1fea62000
USBHost 0x241441000
IOAccessoryManager 0x2414a4000
libIOAccessoryManager.dylib 0x238527000
AccessoryCommunications 0x243b34000
MLAssetIO 0x216cf5000
AccessoryMediaLibrary 0x244f13000
AccessoryNowPlaying 0x23fe46000
AccessoryiAP2Shim 0x241ff3000
AccessoryOOBBTPairing 0x24578b000
AccessoryBLEPairing 0x23f3a5000
AccessoryAssistiveTouch 0x245635000
AccessoryNavigation 0x244b69000
AccessoryHID 0x2415ef000
IOUSBLib 0x100954000
```

```
IOMobileFramebuffer 0x1fd304000
IOKit 0x1db3b2000
IOSurface 0x1f114a000
ImageIO 0x1d8721000
IOSurfaceAccelerator 0x232ad0000
IOAccelerator 0x20127d000
libIOReport.dylib 0x232b9d000
IO80211 0x232cc1000
TextureIO 0x217350000
IOKit 0x241461000
ExternalAccessory 0x1fea62000
USBHost 0x241441000
IOAccessoryManager 0x2414a4000
libIOAccessoryManager.dylib 0x238527000
AccessoryCommunications 0x243b34000
MLAssetIO 0x216cf5000
AccessoryMediaLibrary 0x244f13000
AccessoryNowPlaying 0x23fe46000
AccessoryiAP2Shim 0x241ff3000
AccessoryOOBBTPairing 0x24578b000
AccessoryBLEPairing 0x23f3a5000
AccessoryAssistiveTouch 0x245635000
AccessoryNavigation 0x244b69000
AccessoryHID 0x2415ef000
```

USBHost seems very promising

```js
const m = Process.getModuleByName("USBHost");
 
for (const s of m.enumerateSymbols()) {
    console.log(s.address, s.type, s.name);
}

0x25dec5e00 section ACCTransportIOAccessory_IOAccessoryManagerArrivedNotification
0x25dec5e08 section ACCTransportIOAccessory_USBHostPluginArrivedNotification
0x25dec58a0 section ACCUserDefaultsDomain
0x25dec58a8 section ACCUserDefaultsIapdDomain
0x25dec5a10 section ACCUserDefaultsIapdKey_ChargingPowerBehavior
0x25dec5a08 section ACCUserDefaultsIapdKey_ChargingPowerOverride
0x25dec5a20 section ACCUserDefaultsIapdKey_PretendAccessoryType
0x25dec5a18 section ACCUserDefaultsIapdKey_PretendBatteryLevel
0x25dec5a38 section ACCUserDefaultsIapdNotification
0x25dec58e8 section ACCUserDefaultsKey_ACCAuthProtocolAllowMutualAuth
0x25dec58f0 section ACCUserDefaultsKey_ACCAuthProtocolMaxMessageSize
0x25dec5960 section ACCUserDefaultsKey_ACCAuthProtocolPretendAuth
0x25dec58e0 section ACCUserDefaultsKey_ACCAuthProtocolRoleSupport
0x25dec5928 section ACCUserDefaultsKey_AllowACCAuthProtocolOnAllTransport
0x25dec59b8 section ACCUserDefaultsKey_AllowMFi4DevCertsOnProdDevice
0x25dec5958 section ACCUserDefaultsKey_AllowNFCColorOverride
0x25dec59e0 section ACCUserDefaultsKey_AuthCPStartDelayMs
0x25dec5910 section ACCUserDefaultsKey_AuthTTRForAllTransports
0x25dec58c8 section ACCUserDefaultsKey_BypassTrustDialog
0x25dec5968 section ACCUserDefaultsKey_DeviceIdentityPreArmDateOverride
0x25dec5990 section ACCUserDefaultsKey_DisableAACPAuth
0x25dec5938 section ACCUserDefaultsKey_DisableACCAuthProtocolOnInductive
0x25dec5970 section ACCUserDefaultsKey_DisableAMSHookUp
0x25dec5980 section ACCUserDefaultsKey_DisableCertSupport
0x25dec5988 section ACCUserDefaultsKey_DisableCertVerification
0x25dec59e8 section ACCUserDefaultsKey_DisableChinaInductiveTx
0x25dec59f8 section ACCUserDefaultsKey_DisableIAPHVCFixForAuth
0x25dec5978 section ACCUserDefaultsKey_DisableSNOnly
0x25dec58d8 section ACCUserDefaultsKey_DisableWirelessCTA
0x25dec5930 section ACCUserDefaultsKey_EnableACCAuthProtocolOnNFC
0x25dec5918 section ACCUserDefaultsKey_EnableAuthTimeoutTTR
0x25dec5920 section ACCUserDefaultsKey_EnableDEVNCertSupport
0x25dec58d0 section ACCUserDefaultsKey_EnableTrustDialog
0x25dec5900 section ACCUserDefaultsKey_ForceAuthFail
0x25dec5908 section ACCUserDefaultsKey_ForceAuthTimeout
0x25dec59d8 section ACCUserDefaultsKey_IdentityCertRefreshInterval
0x25dec59d0 section ACCUserDefaultsKey_IdentityCertRefreshState
0x25dec59c8 section ACCUserDefaultsKey_IdentityCertUseIndex
0x25dec59c0 section ACCUserDefaultsKey_IdentityCertUseTime
0x25dec59a0 section ACCUserDefaultsKey_IgnoreAACPAuthStatus
0x25dec5a00 section ACCUserDefaultsKey_IgnoreIsOnAC
0x25dec5998 section ACCUserDefaultsKey_KeepAACPAuthData
0x25dec58c0 section ACCUserDefaultsKey_KnownAccessories
0x25dec5940 section ACCUserDefaultsKey_NFCAnalyticsDate
0x25dec5948 section ACCUserDefaultsKey_NFCColorOverride
0x25dec5950 section ACCUserDefaultsKey_NFCSecondaryColorOverride
0x25dec59b0 section ACCUserDefaultsKey_OverrideCanReceiveInductivePowerOID
0x25dec59f0 section ACCUserDefaultsKey_PowerSourceUpdateBehavior
0x25dec58b8 section ACCUserDefaultsKey_ShowHiddenAccessories
0x25dec58f8 section ACCUserDefaultsKey_TreatAuthCPDEVNAsV3
0x25dec59a8 section ACCUserDefaultsKey_UseCertDataPropertyForAuth
0x25dec58b0 section ACCUserDefaultsLoggingDomain
0x25dec5a28 section ACCUserDefaultsLoggingKey_TransportSignpost
0x25dec5a30 section ACCUserDefaultsNotification
0x2634bd378 section OBJC_CLASS_$_ACCUserDefaults
0x262ec3dc8 section OBJC_CLASS_$_AccessoryEAInterface
0x2634bd3f0 section OBJC_CLASS_$_AccessoryIAPInterface
0x262ec3d78 section OBJC_CLASS_$_AccessoryTransportPluginUSBHost
0x2634bd490 section OBJC_CLASS_$_AccessoryUSBCDCInterface
0x2634bd440 section OBJC_CLASS_$_EAUSBBuffer
0x2634bd3a0 section OBJC_CLASS_$_IAPDataBuffer
0x262ec3df0 section OBJC_CLASS_$_iAP2EASession
0x261332efc section OBJC_IVAR_$_AccessoryEAInterface._allReadBuffers
0x261332ef8 section OBJC_IVAR_$_AccessoryEAInterface._allWriteBuffers
0x261332ef4 section OBJC_IVAR_$_AccessoryEAInterface._dataForAppArray
0x261332f00 section OBJC_IVAR_$_AccessoryEAInterface._deviceID
0x261332f18 section OBJC_IVAR_$_AccessoryEAInterface._inPipe
0x261332f30 section OBJC_IVAR_$_AccessoryEAInterface._interfaceSpeed
0x261332ed8 section OBJC_IVAR_$_AccessoryEAInterface._listenSockRef
0x261332edc section OBJC_IVAR_$_AccessoryEAInterface._listenSockRls
0x261332f28 section OBJC_IVAR_$_AccessoryEAInterface._maxInSize
0x261332f2c section OBJC_IVAR_$_AccessoryEAInterface._maxOutSize
0x261332f14 section OBJC_IVAR_$_AccessoryEAInterface._outPipe
0x261332f04 section OBJC_IVAR_$_AccessoryEAInterface._protocolName
0x261332ef0 section OBJC_IVAR_$_AccessoryEAInterface._readBufferArray
0x261332f0c section OBJC_IVAR_$_AccessoryEAInterface._runLoop
0x261332f08 section OBJC_IVAR_$_AccessoryEAInterface._runLoopThread
0x261332ee8 section OBJC_IVAR_$_AccessoryEAInterface._sockReadDisabled
0x261332ee0 section OBJC_IVAR_$_AccessoryEAInterface._sockRef
0x261332ee4 section OBJC_IVAR_$_AccessoryEAInterface._sockRls
0x261332f10 section OBJC_IVAR_$_AccessoryEAInterface._usbInterface
0x261332f1c section OBJC_IVAR_$_AccessoryEAInterface._usbRls
0x261332eec section OBJC_IVAR_$_AccessoryEAInterface._writeBufferArray
0x261332f44 section OBJC_IVAR_$_AccessoryUSBCDCInterface._cdcConnect
0x261332f3c section OBJC_IVAR_$_AccessoryUSBCDCInterface._cdcDataService
0x261332f58 section OBJC_IVAR_$_AccessoryUSBCDCInterface._deviceID
0x261332f38 section OBJC_IVAR_$_AccessoryUSBCDCInterface._eaSessionUUID
0x261332f34 section OBJC_IVAR_$_AccessoryUSBCDCInterface._endpointUUID
0x261332f48 section OBJC_IVAR_$_AccessoryUSBCDCInterface._notiPort
0x261332f5c section OBJC_IVAR_$_AccessoryUSBCDCInterface._protocolName
0x261332f40 section OBJC_IVAR_$_AccessoryUSBCDCInterface._usbService
0x261332f4c section OBJC_IVAR_$_AccessoryUSBCDCInterface.arena
0x261332f50 section OBJC_IVAR_$_AccessoryUSBCDCInterface.rxBuf
0x261332f54 section OBJC_IVAR_$_AccessoryUSBCDCInterface.txBuf
0x261332ebc section OBJC_IVAR_$_EAUSBBuffer._bufPtr
0x261332ec0 section OBJC_IVAR_$_EAUSBBuffer._bufferLength
0x261332e3c section OBJC_IVAR_$_IAPDataBuffer._dataBufferIn
0x261332e40 section OBJC_IVAR_$_IAPDataBuffer._dataBufferInLen
0x261332ea4 section OBJC_IVAR_$_iAP2EASession._eaSessionUUID
0x261332ea0 section OBJC_IVAR_$_iAP2EASession._endpointUUID
0x261332eb8 section OBJC_IVAR_$_iAP2EASession._isWirelessSession
0x261332ea8 section OBJC_IVAR_$_iAP2EASession._listenSock
0x261332eb4 section OBJC_IVAR_$_iAP2EASession._openPipeFromAppAfterAccept
0x261332eb0 section OBJC_IVAR_$_iAP2EASession._openPipeToAppAfterAccept
0x261332eac section OBJC_IVAR_$_iAP2EASession._sock
0x2634bd350 section OBJC_METACLASS_$_ACCUserDefaults
0x262ec3e18 section OBJC_METACLASS_$_AccessoryEAInterface
0x2634bd418 section OBJC_METACLASS_$_AccessoryIAPInterface
0x262ec3da0 section OBJC_METACLASS_$_AccessoryTransportPluginUSBHost
0x2634bd4b8 section OBJC_METACLASS_$_AccessoryUSBCDCInterface
0x2634bd468 section OBJC_METACLASS_$_EAUSBBuffer
0x2634bd3c8 section OBJC_METACLASS_$_IAPDataBuffer
0x262ec3e40 section OBJC_METACLASS_$_iAP2EASession
0x241442c60 section acc_userDefaultsIapd_boolForKey
0x241442cf4 section acc_userDefaultsIapd_copyArrayForKey
0x241442d40 section acc_userDefaultsIapd_copyDictionaryForKey
0x241442dd4 section acc_userDefaultsIapd_copyDoubleForKey
0x241442d8c section acc_userDefaultsIapd_copyIntegerForKey
0x241442ca8 section acc_userDefaultsIapd_copyStringForKey
0x241442e24 section acc_userDefaultsLogging_boolForKey
0x241442974 section acc_userDefaults_boolForKey
0x241442a08 section acc_userDefaults_copyArrayForKey
0x241442a54 section acc_userDefaults_copyDictionaryForKey
0x241442ae8 section acc_userDefaults_copyDoubleForKey
0x241442aa0 section acc_userDefaults_copyIntegerForKey
0x2414429bc section acc_userDefaults_copyStringForKey
0x241442b38 section acc_userDefaults_setArrayForKey
0x241442bf8 section acc_userDefaults_setDoubleForKey
0x241442b98 section acc_userDefaults_setIntegerForKey
0x241454324 section init_logging
0x241449178 section init_logging_signposts
0x25dec5b90 section kCFACCUserDefaultsIapdKey_ChargingPowerBehavior
0x25dec5b88 section kCFACCUserDefaultsIapdKey_ChargingPowerOverride
0x25dec5ba0 section kCFACCUserDefaultsIapdKey_PretendAccessoryType
0x25dec5b98 section kCFACCUserDefaultsIapdKey_PretendBatteryLevel
0x25dec5a68 section kCFACCUserDefaultsKey_ACCAuthProtocolAllowMutualAuth
0x25dec5a70 section kCFACCUserDefaultsKey_ACCAuthProtocolMaxMessageSize
0x25dec5ae0 section kCFACCUserDefaultsKey_ACCAuthProtocolPretendAuth
0x25dec5a60 section kCFACCUserDefaultsKey_ACCAuthProtocolRoleSupport
0x25dec5aa8 section kCFACCUserDefaultsKey_AllowACCAuthProtocolOnAllTransport
0x25dec5b38 section kCFACCUserDefaultsKey_AllowMFi4DevCertsOnProdDevice
0x25dec5ad8 section kCFACCUserDefaultsKey_AllowNFCColorOverride
0x25dec5b60 section kCFACCUserDefaultsKey_AuthCPStartDelayMs
0x25dec5a90 section kCFACCUserDefaultsKey_AuthTTRForAllTransports
0x25dec5a58 section kCFACCUserDefaultsKey_AuthenticationOverride
0x25dec5ae8 section kCFACCUserDefaultsKey_DeviceIdentityPreArmDateOverride
0x25dec5b10 section kCFACCUserDefaultsKey_DisableAACPAuth
0x25dec5ab8 section kCFACCUserDefaultsKey_DisableACCAuthProtocolOnInductive
0x25dec5af0 section kCFACCUserDefaultsKey_DisableAMSHookUp
0x25dec5b00 section kCFACCUserDefaultsKey_DisableCertSupport
0x25dec5b08 section kCFACCUserDefaultsKey_DisableCertVerification
0x25dec5b68 section kCFACCUserDefaultsKey_DisableChinaInductiveTx
0x25dec5b78 section kCFACCUserDefaultsKey_DisableIAPHVCFixForAuth
0x25dec5af8 section kCFACCUserDefaultsKey_DisableSNOnly
0x25dec5a48 section kCFACCUserDefaultsKey_DisableWirelessCTA
0x25dec5ab0 section kCFACCUserDefaultsKey_EnableACCAuthProtocolOnNFC
0x25dec5a98 section kCFACCUserDefaultsKey_EnableAuthTimeoutTTR
0x25dec5aa0 section kCFACCUserDefaultsKey_EnableDEVNCertSupport
0x25dec5a40 section kCFACCUserDefaultsKey_EnableTrustDialog
0x25dec5a80 section kCFACCUserDefaultsKey_ForceAuthFail
0x25dec5a88 section kCFACCUserDefaultsKey_ForceAuthTimeout
0x25dec5b58 section kCFACCUserDefaultsKey_IdentityCertRefreshInterval
0x25dec5b50 section kCFACCUserDefaultsKey_IdentityCertRefreshState
0x25dec5b48 section kCFACCUserDefaultsKey_IdentityCertUseIndex
0x25dec5b40 section kCFACCUserDefaultsKey_IdentityCertUseTime
0x25dec5b20 section kCFACCUserDefaultsKey_IgnoreAACPAuthStatus
0x25dec5b80 section kCFACCUserDefaultsKey_IgnoreIsOnAC
0x25dec5b18 section kCFACCUserDefaultsKey_KeepAACPAuthData
0x25dec5a50 section kCFACCUserDefaultsKey_MaxOutboundiAP2PacketSize
0x25dec5ac0 section kCFACCUserDefaultsKey_NFCAnalyticsDate
0x25dec5ac8 section kCFACCUserDefaultsKey_NFCColorOverride
0x25dec5ad0 section kCFACCUserDefaultsKey_NFCSecondaryColorOverride
0x25dec5b30 section kCFACCUserDefaultsKey_OverrideCanReceiveInductivePowerOID
0x25dec5b70 section kCFACCUserDefaultsKey_PowerSourceUpdateBehavior
0x25dec5a78 section kCFACCUserDefaultsKey_TreatAuthCPDEVNAsV3
0x25dec5b28 section kCFACCUserDefaultsKey_UseCertDataPropertyForAuth
0x25dec5ba8 section kCFACCUserDefaultsLoggingKey_TransportSignpost
0x241451e90 section platform_systemInfo_copyBluetoothMACAddress
0x241451ec4 section platform_systemInfo_copyBluetoothMACAddressData
0x241451e5c section platform_systemInfo_copySystemName
0x241451ed4 section platform_systemInfo_copyUniqueDeviceID
0x2414520bc section platform_systemInfo_deviceType
0x241451ff4 section platform_systemInfo_isATV
0x241452024 section platform_systemInfo_isApplePencilGen1Supported
0x241452018 section platform_systemInfo_isApplePencilSupported
0x24145200c section platform_systemInfo_isFPGA
0x241451f84 section platform_systemInfo_isIPad
0x241451fe8 section platform_systemInfo_isIPhone
0x241451fdc section platform_systemInfo_isIPod
0x241451f80 section platform_systemInfo_isInternalBuild
0x241452000 section platform_systemInfo_isWatch
0x2414520b0 section platform_systemInfo_supportsBatteryAuthentication
0x241449030 section systemInfo_copyDeviceClass
0x241449128 section systemInfo_copyProductType
0x241449088 section systemInfo_copyRegionCode
0x241448d84 section systemInfo_getCurrentUnixTime
0x241448dd4 section systemInfo_getCurrentUnixTimeMS
0x241448e9c section systemInfo_isDeveloperBuild
0x241449040 section systemInfo_isHomePod
0x241448e30 section systemInfo_isInternalBuild
0x241448f58 section systemInfo_systemSupportsPearl
0x241448fc4 section systemInfo_systemSupportsWAPI
0x262ec3ed0 section usbHostNotificationQ
0x0 undefined ACCTransportEANative_DataArrivedNotification
0x0 undefined ACCTransportEANative_EASessionUUID
0x0 undefined ACCTransportEANative_EndpointUUID
0x0 undefined ACCTransportEANative_OpenSocketFromAccessoryToAppNotification
0x0 undefined ACCTransportEANative_OpenSocketFromAppToAccessoryNotification
0x0 undefined CFDictionaryCreateMutable
0x0 undefined CFDictionarySetValue
0x0 undefined CFEqual
0x0 undefined CFGetTypeID
0x0 undefined CFNumberCreate
0x0 undefined CFNumberGetValue
0x0 undefined CFRelease
0x0 undefined CFRetain
0x0 undefined CFRunLoopAddSource
0x0 undefined CFRunLoopGetCurrent
0x0 undefined CFRunLoopGetMain
0x0 undefined CFRunLoopRun
0x0 undefined CFRunLoopSourceInvalidate
0x0 undefined CFRunLoopStop
0x0 undefined CFSocketCreateRunLoopSource
0x0 undefined CFSocketCreateWithNative
0x0 undefined CFSocketDisableCallBacks
0x0 undefined CFSocketEnableCallBacks
0x0 undefined CFSocketInvalidate
0x0 undefined CFStringCompare
0x0 undefined CFStringGetTypeID
0x0 undefined CFUUIDGetConstantUUIDWithBytes
0x0 undefined CFUUIDGetUUIDBytes
0x0 undefined IOConnectCallAsyncMethod
0x0 undefined IOConnectCallMethod
0x0 undefined IOConnectMapMemory
0x0 undefined IOConnectUnmapMemory
0x0 undefined IOCreatePlugInInterfaceForService
0x0 undefined IOIteratorNext
0x0 undefined IONotificationPortCreate
0x0 undefined IONotificationPortDestroy
0x0 undefined IONotificationPortGetMachPort
0x0 undefined IONotificationPortGetRunLoopSource
0x0 undefined IONotificationPortSetDispatchQueue
0x0 undefined IOObjectConformsTo
0x0 undefined IOObjectRelease
0x0 undefined IOObjectRetain
0x0 undefined IORegistryEntryCreateCFProperties
0x0 undefined IORegistryEntryCreateCFProperty
0x0 undefined IORegistryEntryGetChildIterator
0x0 undefined IORegistryEntryGetName
0x0 undefined IORegistryEntryGetParentEntry
0x0 undefined IORegistryEntryGetRegistryEntryID
0x0 undefined IORegistryEntryIDMatching
0x0 undefined IORegistryEntrySetCFProperties
0x0 undefined IOServiceAddMatchingNotification
0x0 undefined IOServiceClose
0x0 undefined IOServiceGetBusyState
0x0 undefined IOServiceGetMatchingService
0x0 undefined IOServiceMatching
0x0 undefined IOServiceOpen
0x0 undefined IOServiceWaitQuiet
0x0 undefined MGCopyAnswer
0x0 undefined MGGetBoolAnswer
0x0 undefined MGGetStringAnswer
0x0 undefined NSInternalInconsistencyException
0x0 undefined NSLog
0x0 undefined NSStringFromClass
0x0 undefined NSStringFromSelector
0x0 undefined OBJC_CLASS_$_ACCTransportPlugin
0x0 undefined OBJC_CLASS_$_NSData
0x0 undefined OBJC_CLASS_$_NSDate
0x0 undefined OBJC_CLASS_$_NSDictionary
0x0 undefined OBJC_CLASS_$_NSException
0x0 undefined OBJC_CLASS_$_NSLock
0x0 undefined OBJC_CLASS_$_NSMutableArray
0x0 undefined OBJC_CLASS_$_NSMutableDictionary
0x0 undefined OBJC_CLASS_$_NSNotificationCenter
0x0 undefined OBJC_CLASS_$_NSNumber
0x0 undefined OBJC_CLASS_$_NSObject
0x0 undefined OBJC_CLASS_$_NSRunLoop
0x0 undefined OBJC_CLASS_$_NSString
0x0 undefined OBJC_CLASS_$_NSThread
0x0 undefined OBJC_CLASS_$_NSUserDefaults
0x0 undefined OBJC_METACLASS_$_ACCTransportPlugin
0x0 undefined OBJC_METACLASS_$_NSObject
0x0 undefined OBJC_METACLASS_$_NSUserDefaults
0x0 undefined _Block_object_dispose
0x0 undefined _NSConcreteGlobalBlock
0x0 undefined _NSConcreteStackBlock
0x0 undefined _Unwind_Resume
0x0 undefined __CFConstantStringClassReference
0x0 undefined __chkstk_darwin
0x0 undefined __objc_personality_v0
0x0 undefined __stack_chk_fail
0x0 undefined __stack_chk_guard
0x0 undefined __strlcpy_chk
0x0 undefined _dispatch_main_q
0x0 undefined _objc_empty_cache
0x0 undefined _os_log_debug_impl
0x0 undefined _os_log_default
0x0 undefined _os_log_error_impl
0x0 undefined _os_log_impl
0x0 undefined _os_signpost_emit_with_name_impl
0x0 undefined bind
0x0 undefined calloc
0x0 undefined cfsetispeed
0x0 undefined cfsetospeed
0x0 undefined close
0x0 undefined dispatch_async
0x0 undefined dispatch_once
0x0 undefined dispatch_queue_create
0x0 undefined dispatch_sync
0x0 undefined free
0x0 undefined ioctl
0x0 undefined kACCInfo_FirmwareVersionActive
0x0 undefined kACCInfo_HardwareVersion
0x0 undefined kACCInfo_Manufacturer
0x0 undefined kACCInfo_Model
0x0 undefined kACCInfo_Name
0x0 undefined kACCInfo_SerialNumber
0x0 undefined kACCProperties_Endpoint_EA_SessionOpen
0x0 undefined kACCProperties_Endpoint_EA_SessionUUID
0x0 undefined kCFAllocatorDefault
0x0 undefined kCFAllocatorSystemDefault
0x0 undefined kCFCopyStringDictionaryKeyCallBacks
0x0 undefined kCFRunLoopCommonModes
0x0 undefined kCFRunLoopDefaultMode
0x0 undefined kCFTypeDictionaryValueCallBacks
0x0 undefined kIOMasterPortDefault
0x0 undefined listen
0x0 undefined mach_task_self_
0x0 undefined malloc
0x0 undefined memset
0x0 undefined notify_post
0x0 undefined notify_register_check
0x0 undefined notify_set_state
0x0 undefined objc_alloc
0x0 undefined objc_alloc_init
0x0 undefined objc_autoreleaseReturnValue
0x0 undefined objc_claimAutoreleasedReturnValue
0x0 undefined objc_copyWeak
0x0 undefined objc_destroyWeak
0x0 undefined objc_enumerationMutation
0x0 undefined objc_initWeak
0x0 undefined objc_loadWeakRetained
0x0 undefined objc_msgSend
0x0 undefined objc_msgSendSuper2
0x0 undefined objc_opt_class
0x0 undefined objc_opt_new
0x0 undefined objc_release
0x0 undefined objc_release_x1
0x0 undefined objc_release_x19
0x0 undefined objc_release_x20
0x0 undefined objc_release_x21
0x0 undefined objc_release_x22
0x0 undefined objc_release_x23
0x0 undefined objc_release_x24
0x0 undefined objc_release_x25
0x0 undefined objc_release_x26
0x0 undefined objc_release_x27
0x0 undefined objc_release_x28
0x0 undefined objc_release_x8
0x0 undefined objc_release_x9
0x0 undefined objc_retain
0x0 undefined objc_retainAutorelease
0x0 undefined objc_retainAutoreleaseReturnValue
0x0 undefined objc_retainBlock
0x0 undefined objc_retain_x1
0x0 undefined objc_retain_x19
0x0 undefined objc_retain_x2
0x0 undefined objc_retain_x20
0x0 undefined objc_retain_x21
0x0 undefined objc_retain_x22
0x0 undefined objc_retain_x23
0x0 undefined objc_retain_x24
0x0 undefined objc_retain_x25
0x0 undefined objc_retain_x26
0x0 undefined objc_retain_x27
0x0 undefined objc_retain_x28
0x0 undefined objc_retain_x3
0x0 undefined objc_retain_x4
0x0 undefined objc_retain_x5
0x0 undefined objc_retain_x8
0x0 undefined objc_setProperty_nonatomic_copy
0x0 undefined objc_storeStrong
0x0 undefined objc_storeWeak
0x0 undefined os_log_create
0x0 undefined os_log_type_enabled
0x0 undefined os_signpost_enabled
0x0 undefined printf
0x0 undefined recv
0x0 undefined send
0x0 undefined setsockopt
0x0 undefined snprintf
0x0 undefined socket
0x0 undefined unlink
```



This is a trace from accessoryd:
```
/* TID 0xee13 */
 14715 ms  mach_msg_overwrite()
 14716 ms  mach_msg_overwrite()
 14717 ms  mach_msg_overwrite()
 14722 ms  mach_msg_overwrite()
           /* TID 0xa81f */
 14722 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 14723 ms  mach_msg_overwrite()
           /* TID 0xa81f */
 14723 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 14723 ms  mach_msg_overwrite()
 14723 ms  mach_msg_overwrite()
 14743 ms  mach_msg_overwrite()
 14744 ms  mach_msg_overwrite()
 14748 ms  mach_msg_overwrite()
 14749 ms  mach_msg_overwrite()
           /* TID 0x103 */
 14753 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 14753 ms  __sfvwrite()
           /* TID 0x103 */
 14753 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 14753 ms  av_readwrite_dispatch_queue_read()
 14754 ms  __sfvwrite()
 14754 ms  __sfvwrite()
 14754 ms  __sfvwrite()
 14754 ms  __sfvwrite()
 14755 ms  __sfvwrite()
 14755 ms  __sfvwrite()
 14755 ms  __sfvwrite()
 14755 ms  __sfvwrite()
 14755 ms  __sfvwrite()
 14755 ms  __sfvwrite()
 14755 ms  __sfvwrite()
 14755 ms  __sfvwrite()
 14755 ms  av_readwrite_dispatch_queue_read()
 14756 ms  __sfvwrite()
 14756 ms  __sfvwrite()
 14757 ms  __sfvwrite()
 14758 ms  __sfvwrite()
 14758 ms  __sfvwrite()
 14758 ms  __sfvwrite()
 14758 ms  __sfvwrite()
 14758 ms  __sfvwrite()
 14758 ms  __sfvwrite()
           /* TID 0xa81f */
 14758 ms  mach_msg_overwrite()
 14758 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 14758 ms  __sfvwrite()
 14758 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xa81f */
 14760 ms  mach_msg_overwrite()
 14761 ms  mach_msg_overwrite()
 14761 ms  mach_msg_overwrite()
 14763 ms  mach_msg_overwrite()
 14763 ms  mach_msg_overwrite()
 14764 ms  mach_msg_overwrite()
 14764 ms  mach_msg_overwrite()
 14765 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 14766 ms     | av_readwrite_dispatch_queue_read()
 14766 ms     |    | av_readwrite_dispatch_queue_read()
           /* TID 0xa81f */
 14766 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 14767 ms     | __sfvwrite()
 14767 ms     | __sfvwrite()
 14767 ms     | __sfvwrite()
 14767 ms     | __sfvwrite()
 14767 ms  __sfvwrite()
 14767 ms  __sfvwrite()
 14767 ms  mach_msg_overwrite()
 14767 ms  mach_msg_overwrite()
 14767 ms  mach_msg_overwrite()
 14768 ms  av_readwrite_dispatch_queue_read()
 14768 ms  mach_msg_overwrite()
 14768 ms  av_readwrite_dispatch_queue_read()
 14768 ms  av_readwrite_dispatch_queue_read()
 14769 ms  __sfvwrite()
 14769 ms  _ZNK13CoreAnalytics6Client15sendEventAlwaysENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS1_8functionIFN10applesauce3xpc6objectEvEEE18XPCMessagePriority18EventPayloadFormat()
 14769 ms     | _ZNK13CoreAnalytics6Client14sendXpcMessageEN10applesauce3xpc4dictE18XPCMessagePriorityb()
 14769 ms     |    | av_readwrite_dispatch_queue_read()
 14769 ms     |    |    | _ZNK13CoreAnalytics6Client19sendXpcMessage_syncEN10applesauce3xpc4dictE18XPCMessagePriorityb()
 14770 ms  xpc_connection_send_message()
 14770 ms     | dispatch_mach_send_with_result()
 14770 ms  xpc_connection_send_message()
 14770 ms     | dispatch_mach_send_with_result()
 14770 ms  xpc_connection_send_message()
 14770 ms     | dispatch_mach_send_with_result()
 14771 ms  xpc_connection_send_message()
 14771 ms     | dispatch_mach_send_with_result()
           /* TID 0xac4b */
 14771 ms  av_readwrite_dispatch_queue_read()
 14771 ms  xpc_connection_send_message_with_reply()
           /* TID 0xee13 */
 14771 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xac4b */
 14771 ms     | dispatch_mach_send_with_result_and_async_reply_4libxpc()
           /* TID 0xee13 */
 14771 ms  av_readwrite_dispatch_queue_read()
 14772 ms  __sfvwrite()
 14772 ms  xpc_connection_send_message()
 14772 ms     | dispatch_mach_send_with_result()
 14772 ms  xpc_connection_send_message()
 14772 ms     | dispatch_mach_send_with_result()
 14772 ms  xpc_connection_send_message()
 14772 ms     | dispatch_mach_send_with_result()
 14772 ms  xpc_connection_send_message()
 14772 ms     | dispatch_mach_send_with_result()
 14773 ms  __sfvwrite()
 14773 ms  __sfvwrite()
 14773 ms  __sfvwrite()
 14773 ms  __sfvwrite()
 14773 ms  __sfvwrite()
 14773 ms  __sfvwrite()
 14773 ms  __sfvwrite()
 14773 ms  __sfvwrite()
           /* TID 0xac4b */
 14774 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xa81f */
 14775 ms  mach_msg_overwrite()
 14775 ms  mach_msg_overwrite()
 14775 ms  __sfvwrite()
 14775 ms  mach_msg_overwrite()
 14775 ms  mach_msg_overwrite()
           /* TID 0xac4b */
 14781 ms  mach_msg_overwrite()
 14782 ms  mach_msg_overwrite()
 14782 ms  mach_msg_overwrite()
 14783 ms  mach_msg_overwrite()
 14788 ms  mach_msg_overwrite()
 14788 ms  mach_msg_overwrite()
 14788 ms  mach_msg_overwrite()
 14788 ms  mach_msg_overwrite()
 14788 ms  __sfvwrite()
 14789 ms  mach_msg_overwrite()
 14792 ms  mach_msg_overwrite()
 14793 ms  mach_msg_overwrite()
 14797 ms  mach_msg_overwrite()
 14798 ms  mach_msg_overwrite()
           /* TID 0x103 */
 14820 ms  mach_msg_overwrite()
 14909 ms  mach_msg_overwrite()
 14909 ms  mach_msg_overwrite()
           /* TID 0xac4b */
 14909 ms  av_readwrite_dispatch_queue_read()
 14909 ms  __sfvwrite()
 14909 ms  xpc_connection_send_message()
 14909 ms     | dispatch_mach_send_with_result()
 14910 ms  xpc_connection_send_message()
 14910 ms     | dispatch_mach_send_with_result()
 14910 ms  xpc_connection_send_message()
 14910 ms     | dispatch_mach_send_with_result()
 14910 ms  xpc_connection_send_message()
 14910 ms     | dispatch_mach_send_with_result()
 14910 ms  __sfvwrite()
 14910 ms  mach_msg_overwrite()
 14910 ms  mach_msg_overwrite()
 14910 ms  __sfvwrite()
 14910 ms  __sfvwrite()
 14910 ms  __sfvwrite()
 14910 ms  __sfvwrite()
 14910 ms  __sfvwrite()
 14910 ms  __sfvwrite()
 14910 ms  __sfvwrite()
 14910 ms  __sfvwrite()
 14910 ms  __sfvwrite()
 14911 ms  __sfvwrite()
 14911 ms  av_readwrite_dispatch_queue_read()
           /* TID 0x103 */
 14921 ms  mach_msg_overwrite()
 14921 ms  mach_msg_overwrite()
 14930 ms  mach_msg_overwrite()
 14930 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 14930 ms  __sfvwrite()
 14930 ms  __sfvwrite()
 14930 ms  __sfvwrite()
 14930 ms  __sfvwrite()
 14930 ms  __sfvwrite()
 14930 ms  __sfvwrite()
 14930 ms  __sfvwrite()
 14930 ms  __sfvwrite()
 14930 ms  __sfvwrite()
 14930 ms  __sfvwrite()
 14930 ms  __sfvwrite()
 14930 ms  __sfvwrite()
 14930 ms  __sfvwrite()
 14931 ms  __sfvwrite()
 14931 ms  __sfvwrite()
 14931 ms  __sfvwrite()
 14931 ms  __sfvwrite()
 14931 ms  __sfvwrite()
 14931 ms  av_readwrite_dispatch_queue_read()
           /* TID 0x103 */
 14952 ms  mach_msg_overwrite()
 14952 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 14952 ms  __sfvwrite()
 14952 ms  __sfvwrite()
 14952 ms  __sfvwrite()
 14952 ms  __sfvwrite()
 14952 ms  __sfvwrite()
 14952 ms  __sfvwrite()
 14952 ms  __sfvwrite()
 14952 ms  __sfvwrite()
 14952 ms  __sfvwrite()
 14952 ms  av_readwrite_dispatch_queue_read()
 14952 ms     | __sfvwrite()
 14952 ms     | __sfvwrite()
 14952 ms     | __sfvwrite()
 14952 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14953 ms     | __sfvwrite()
 14954 ms     | __sfvwrite()
 14954 ms     | __sfvwrite()
 14954 ms     | __sfvwrite()
 14954 ms     | __sfvwrite()
 14954 ms     | __sfvwrite()
 14954 ms     | __sfvwrite()
 14954 ms     | __sfvwrite()
 14954 ms     | __sfvwrite()
 14954 ms     | __sfvwrite()
 14954 ms     | __sfvwrite()
 14954 ms     | __sfvwrite()
 14954 ms     | __sfvwrite()
 14954 ms     | __sfvwrite()
 14954 ms     | __sfvwrite()
 14954 ms     | av_readwrite_dispatch_queue_read()
 14954 ms  __sfvwrite()
 14954 ms  __sfvwrite()
 14954 ms  __sfvwrite()
 14954 ms  __sfvwrite()
 14954 ms  __sfvwrite()
 14954 ms  __sfvwrite()
 14954 ms  __sfvwrite()
 14954 ms  __sfvwrite()
 14954 ms  __sfvwrite()
 14955 ms  av_readwrite_dispatch_queue_read()
 14955 ms     | mach_msg_overwrite()
 14955 ms     | mach_msg_overwrite()
           /* TID 0x103 */
 14970 ms  mach_msg_overwrite()
 14970 ms  mach_msg_overwrite()
 15161 ms  mach_msg_overwrite()
 15161 ms  mach_msg_overwrite()
 15364 ms  mach_msg_overwrite()
 15364 ms  mach_msg_overwrite()
 15448 ms  mach_msg_overwrite()
 15448 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 15448 ms  __sfvwrite()
 15448 ms  __sfvwrite()
 15448 ms  __sfvwrite()
 15448 ms  __sfvwrite()
 15448 ms  __sfvwrite()
 15449 ms  __sfvwrite()
 15449 ms  __sfvwrite()
 15449 ms  __sfvwrite()
 15449 ms  __sfvwrite()
 15449 ms  __sfvwrite()
 15449 ms  mach_msg_overwrite()
 15449 ms  mach_msg_overwrite()
 15449 ms  __sfvwrite()
 15450 ms  __sfvwrite()
 15450 ms  __sfvwrite()
 15450 ms  __sfvwrite()
 15450 ms  __sfvwrite()
 15450 ms  __sfvwrite()
 15450 ms  __sfvwrite()
 15450 ms  __sfvwrite()
 15450 ms  __sfvwrite()
 15451 ms  __sfvwrite()
 15451 ms  __sfvwrite()
 15451 ms  __sfvwrite()
 15451 ms  __sfvwrite()
 15451 ms  __sfvwrite()
 15451 ms  __sfvwrite()
 15451 ms  __sfvwrite()
 15452 ms  SecPolicyCreateiAP()
 15453 ms  av_readwrite_dispatch_queue_read()
 15453 ms  av_readwrite_dispatch_queue_read()
 15453 ms  av_readwrite_dispatch_queue_read()
 15453 ms  av_readwrite_dispatch_queue_read()
 15453 ms  av_readwrite_dispatch_queue_read()
 15453 ms     | securityd_send_sync_and_do()
 15453 ms     |    | mach_msg_overwrite()
 15454 ms     |    | mach_msg_overwrite()
 15454 ms     |    | mach_msg_overwrite()
 15454 ms     |    | _xpc_dictionary_extract_mach_send()
 15455 ms     |    | xpc_connection_send_message_with_reply_sync()
 15455 ms     |    |    | dispatch_mach_send_with_result_and_wait_for_reply()
 15455 ms     |    |    |    | mach_msg_overwrite()
 15460 ms     |    | __sfvwrite()
 15460 ms     |    | av_readwrite_dispatch_queue_read()
 15460 ms     |    | av_readwrite_dispatch_queue_read()
 15460 ms     |    | __sfvwrite()
 15460 ms  av_readwrite_dispatch_queue_read()
 15461 ms  __sfvwrite()
 15461 ms  __sfvwrite()
 15461 ms  __sfvwrite()
 15461 ms  __sfvwrite()
 15461 ms  __sfvwrite()
 15461 ms  __sfvwrite()
 15461 ms  __sfvwrite()
 15461 ms  __sfvwrite()
 15461 ms  __sfvwrite()
 15461 ms  __sfvwrite()
 15461 ms  __sfvwrite()
 15462 ms  __sfvwrite()
 15462 ms  __sfvwrite()
 15462 ms  __sfvwrite()
 15462 ms  __sfvwrite()
 15462 ms  __sfvwrite()
 15462 ms  __sfvwrite()
 15462 ms  __sfvwrite()
 15462 ms  __sfvwrite()
 15462 ms  __sfvwrite()
 15462 ms  __sfvwrite()
 15462 ms  __sfvwrite()
 15462 ms  __sfvwrite()
 15462 ms  __sfvwrite()
 15462 ms  __sfvwrite()
 15462 ms  __sfvwrite()
 15462 ms  __sfvwrite()
 15463 ms  __sfvwrite()
 15463 ms  __sfvwrite()
 15463 ms  __sfvwrite()
 15463 ms  __sfvwrite()
 15463 ms  __sfvwrite()
 15463 ms  __sfvwrite()
 15463 ms  __sfvwrite()
 15463 ms  __sfvwrite()
 15463 ms  __sfvwrite()
 15463 ms  __sfvwrite()
 15463 ms  __sfvwrite()
 15463 ms  __sfvwrite()
 15463 ms  __sfvwrite()
 15463 ms  __sfvwrite()
 15464 ms  __sfvwrite()
 15464 ms  __sfvwrite()
 15464 ms  av_readwrite_dispatch_queue_read()
 15464 ms  __sfvwrite()
 15464 ms  __sfvwrite()
 15464 ms  __sfvwrite()
 15464 ms  __sfvwrite()
 15464 ms  __sfvwrite()
 15464 ms  __sfvwrite()
 15464 ms  __sfvwrite()
 15464 ms  __sfvwrite()
 15464 ms  __sfvwrite()
 15464 ms  av_readwrite_dispatch_queue_read()
 15772 ms  sendAsyncAssertionMsg()
 15772 ms     | xpc_connection_send_message_with_reply_sync()
 15772 ms     |    | dispatch_mach_send_with_result_and_wait_for_reply()
 15772 ms     |    |    | mach_msg_overwrite()
           /* TID 0x103 */
 15959 ms  mach_msg_overwrite()
 15959 ms  mach_msg_overwrite()
 16010 ms  mach_msg_overwrite()
           /* TID 0xac4b */
 16010 ms  __sfvwrite()
           /* TID 0x103 */
 16010 ms  mach_msg_overwrite()
           /* TID 0xac4b */
 16011 ms  __sfvwrite()
 16011 ms  __sfvwrite()
 16011 ms  __sfvwrite()
 16011 ms  __sfvwrite()
 16011 ms  __sfvwrite()
 16011 ms  __sfvwrite()
 16011 ms  __sfvwrite()
 16011 ms  __sfvwrite()
 16011 ms  __sfvwrite()
 16011 ms  __sfvwrite()
 16012 ms  __sfvwrite()
 16012 ms  __sfvwrite()
 16012 ms  __sfvwrite()
 16012 ms  __sfvwrite()
 16012 ms  __sfvwrite()
 16012 ms  __sfvwrite()
 16012 ms  SecPolicyCreateiAP()
 16013 ms  av_readwrite_dispatch_queue_read()
 16013 ms  av_readwrite_dispatch_queue_read()
 16013 ms  av_readwrite_dispatch_queue_read()
 16013 ms  av_readwrite_dispatch_queue_read()
 16013 ms  av_readwrite_dispatch_queue_read()
 16013 ms     | securityd_send_sync_and_do()
 16013 ms     |    | mach_msg_overwrite()
 16014 ms     |    | mach_msg_overwrite()
 16014 ms     |    | mach_msg_overwrite()
 16014 ms     |    | _xpc_dictionary_extract_mach_send()
 16015 ms     |    | xpc_connection_send_message_with_reply_sync()
 16015 ms     |    |    | dispatch_mach_send_with_result_and_wait_for_reply()
 16015 ms     |    |    |    | mach_msg_overwrite()
 16020 ms     |    | __sfvwrite()
 16020 ms     |    | av_readwrite_dispatch_queue_read()
 16020 ms     |    | av_readwrite_dispatch_queue_read()
 16020 ms     |    | __sfvwrite()
 16021 ms  av_readwrite_dispatch_queue_read()
 16021 ms  av_readwrite_dispatch_queue_read()
 16021 ms  ccn_write_int_size()
 16021 ms  ccn_write_int_size()
 16021 ms  ccn_write_int_size()
 16021 ms  ccn_write_int()
 16021 ms     | ccn_write_uint()
 16021 ms     |    | ccn_write_uint_size()
 16021 ms  ccn_write_int_size()
 16021 ms  ccn_write_int()
 16021 ms     | ccn_write_uint()
 16021 ms     |    | ccn_write_uint_size()
 16022 ms  ccn_write_uint_padded_ct()
 16022 ms     | ccn_write_uint_size()
 16023 ms  ccn_write_uint_padded_ct()
 16023 ms     | ccn_write_uint_size()
 16023 ms  SecCertificateCopyiAPAuthCapabilities()
 16023 ms  mach_msg_overwrite()
 16023 ms  mach_msg_overwrite()
 16023 ms  __sfvwrite()
 16023 ms  __sfvwrite()
 16023 ms  __sfvwrite()
 16023 ms  __sfvwrite()
 16023 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  __sfvwrite()
 16024 ms  SecCertificateCopyiAPAuthCapabilities()
 16024 ms  __sfvwrite()
 16025 ms  __sfvwrite()
 16025 ms  av_readwrite_dispatch_queue_read()
 16025 ms  SecCertificateCopyiAPAuthCapabilities()
           /* TID 0xee13 */
 16026 ms  mach_msg_overwrite()
 16026 ms  mach_msg_overwrite()
 16026 ms  mach_msg_overwrite()
 16027 ms  mach_msg_overwrite()
 16030 ms  mach_msg_overwrite()
 16030 ms  mach_msg_overwrite()
 16035 ms  mach_msg_overwrite()
 16035 ms  mach_msg_overwrite()
 16036 ms  mach_msg_overwrite()
 16036 ms  mach_msg_overwrite()
 16041 ms  mach_msg_overwrite()
 16041 ms  mach_msg_overwrite()
           /* TID 0xac4b */
 16041 ms  av_readwrite_dispatch_queue_read()
 16041 ms  xpc_connection_send_message()
 16041 ms     | dispatch_mach_send_with_result()
 16041 ms  xpc_connection_send_message()
 16041 ms     | dispatch_mach_send_with_result()
 16042 ms  mach_msg_overwrite()
 16042 ms  mach_msg_overwrite()
 16042 ms  xpc_connection_send_message()
 16042 ms     | dispatch_mach_send_with_result()
 16042 ms  xpc_connection_send_message()
 16042 ms     | dispatch_mach_send_with_result()
 16042 ms  xpc_connection_send_message()
 16042 ms     | dispatch_mach_send_with_result()
 16042 ms  xpc_connection_send_message()
 16042 ms     | dispatch_mach_send_with_result()
 16043 ms  xpc_connection_send_message()
 16043 ms     | dispatch_mach_send_with_result()
 16043 ms  xpc_connection_send_message()
 16043 ms     | dispatch_mach_send_with_result()
 16043 ms  __sfvwrite()
 16043 ms  __sfvwrite()
 16043 ms  __sfvwrite()
 16043 ms  __sfvwrite()
 16043 ms  __sfvwrite()
 16043 ms  __sfvwrite()
 16043 ms  __sfvwrite()
 16043 ms  __sfvwrite()
 16043 ms  __sfvwrite()
 16043 ms  av_readwrite_dispatch_queue_read()
 16044 ms  __sfvwrite()
 16044 ms  __sfvwrite()
 16044 ms  __sfvwrite()
 16044 ms  __sfvwrite()
 16044 ms  __sfvwrite()
 16044 ms  __sfvwrite()
 16044 ms  __sfvwrite()
 16044 ms  __sfvwrite()
 16044 ms  __sfvwrite()
 16044 ms  av_readwrite_dispatch_queue_read()
           /* TID 0x103 */
 16064 ms  mach_msg_overwrite()
 16064 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 16064 ms  __sfvwrite()
 16064 ms  __sfvwrite()
 16064 ms  __sfvwrite()
 16064 ms  __sfvwrite()
 16064 ms  __sfvwrite()
 16064 ms  __sfvwrite()
 16064 ms  __sfvwrite()
 16064 ms  __sfvwrite()
 16064 ms  __sfvwrite()
 16064 ms  __sfvwrite()
 16064 ms  __sfvwrite()
 16064 ms  __sfvwrite()
 16064 ms  __sfvwrite()
 16064 ms  __sfvwrite()
 16064 ms  __sfvwrite()
 16064 ms  __sfvwrite()
 16064 ms  __sfvwrite()
 16064 ms  __sfvwrite()
 16065 ms  av_readwrite_dispatch_queue_read()
           /* TID 0x103 */
 16079 ms  mach_msg_overwrite()
 16080 ms  mach_msg_overwrite()
 16082 ms  mach_msg_overwrite()
 16190 ms  mach_msg_overwrite()
 16190 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 16190 ms  __sfvwrite()
 16190 ms  __sfvwrite()
 16190 ms  __sfvwrite()
 16190 ms  __sfvwrite()
 16190 ms  __sfvwrite()
 16190 ms  __sfvwrite()
 16190 ms  __sfvwrite()
 16190 ms  __sfvwrite()
 16191 ms  __sfvwrite()
 16191 ms  av_readwrite_dispatch_queue_read()
 16192 ms  mach_msg_overwrite()
 16192 ms  mach_msg_overwrite()
 16192 ms  __sfvwrite()
 16192 ms  __sfvwrite()
 16192 ms  __sfvwrite()
 16192 ms  __sfvwrite()
 16192 ms  __sfvwrite()
 16192 ms  __sfvwrite()
 16193 ms  __sfvwrite()
 16193 ms  __sfvwrite()
 16193 ms  __sfvwrite()
 16193 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xac4b */
 16193 ms  av_readwrite_dispatch_queue_read()
 16194 ms  mach_msg_overwrite()
 16194 ms  __sfvwrite()
 16194 ms  __sfvwrite()
 16194 ms  __sfvwrite()
 16194 ms  __sfvwrite()
 16194 ms  __sfvwrite()
 16194 ms  __sfvwrite()
 16194 ms  __sfvwrite()
 16194 ms  __sfvwrite()
 16194 ms  __sfvwrite()
 16194 ms  __sfvwrite()
 16195 ms  __sfvwrite()
 16195 ms  __sfvwrite()
 16195 ms  __sfvwrite()
 16195 ms  __sfvwrite()
 16195 ms  __sfvwrite()
 16195 ms  __sfvwrite()
 16195 ms  __sfvwrite()
 16195 ms  __sfvwrite()
 16195 ms  __sfvwrite()
 16195 ms  writev(fd=0x2, iov=0x16e2c64c8, iovcnt=0x3)
 16196 ms  xpc_connection_send_message()
 16196 ms     | dispatch_mach_send_with_result()
 16196 ms  xpc_connection_send_message()
 16196 ms     | dispatch_mach_send_with_result()
 16196 ms  xpc_connection_send_message()
 16197 ms     | dispatch_mach_send_with_result()
 16197 ms  xpc_connection_send_message()
 16197 ms     | dispatch_mach_send_with_result()
 16197 ms  mach_msg_overwrite()
 16197 ms  av_readwrite_dispatch_queue_read()
 16197 ms  av_readwrite_dispatch_queue_read()
 16197 ms  __sfvwrite()
 16198 ms  __sfvwrite()
 16198 ms  __sfvwrite()
 16198 ms  xpc_connection_send_message()
 16198 ms     | dispatch_mach_send_with_result()
 16198 ms  xpc_connection_send_message()
 16198 ms     | dispatch_mach_send_with_result()
 16199 ms  xpc_connection_send_message()
 16199 ms     | dispatch_mach_send_with_result()
 16199 ms  xpc_connection_send_message()
 16199 ms     | dispatch_mach_send_with_result()
 16199 ms  av_readwrite_dispatch_queue_read()
 16199 ms  av_readwrite_dispatch_queue_read()
 16200 ms  __sfvwrite()
 16200 ms  __sfvwrite()
 16201 ms  av_readwrite_dispatch_queue_read()
 16201 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 16201 ms  mach_msg_overwrite()
 16201 ms  mach_msg_overwrite()
 16205 ms  mach_msg_overwrite()
           /* TID 0xac4b */
 16205 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 16206 ms  mach_msg_overwrite()
           /* TID 0xac4b */
 16206 ms  av_readwrite_dispatch_queue_read()
 16207 ms  __sfvwrite()
 16207 ms  av_readwrite_dispatch_queue_read()
 16207 ms  av_readwrite_dispatch_queue_read()
 16208 ms  av_readwrite_dispatch_queue_read()
 16208 ms  __sfvwrite()
 16208 ms  __sfvwrite()
 16208 ms  mach_msg_overwrite()
 16208 ms  mach_msg_overwrite()
 16209 ms  mach_msg_overwrite()
 16209 ms  mach_msg_overwrite()
 16209 ms  xpc_connection_send_message()
 16209 ms     | dispatch_mach_send_with_result()
           /* TID 0xf41b */
 16209 ms  __sfvwrite()
 16209 ms  __sfvwrite()
           /* TID 0xac4b */
 16209 ms  xpc_connection_send_message()
           /* TID 0xf41b */
 16209 ms  __sfvwrite()
 16210 ms  __sfvwrite()
           /* TID 0xac4b */
 16210 ms     | dispatch_mach_send_with_result()
           /* TID 0xee13 */
 16210 ms  xpc_connection_send_message()
 16210 ms     | dispatch_mach_send_with_result()
           /* TID 0xac4b */
 16210 ms  xpc_connection_send_message()
 16210 ms     | dispatch_mach_send_with_result()
 16210 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 16210 ms  __sfvwrite()
 16210 ms  __sfvwrite()
           /* TID 0xac4b */
 16211 ms  xpc_connection_send_message()
 16211 ms     | dispatch_mach_send_with_result()
 16211 ms  mach_msg_overwrite()
 16211 ms  xpc_connection_send_message()
 16211 ms     | dispatch_mach_send_with_result()
           /* TID 0xf41b */
 16211 ms  av_readwrite_dispatch_queue_read()
 16211 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xee13 */
 16211 ms  xpc_connection_send_message()
 16211 ms     | dispatch_mach_send_with_result()
           /* TID 0xf41b */
 16211 ms  __sfvwrite()
 16212 ms  __sfvwrite()
           /* TID 0xee13 */
 16212 ms  xpc_connection_send_message()
 16212 ms     | dispatch_mach_send_with_result()
           /* TID 0xf41b */
 16212 ms  __sfvwrite()
           /* TID 0xee13 */
 16212 ms  xpc_connection_send_message()
 16212 ms     | dispatch_mach_send_with_result()
           /* TID 0xa81f */
 16212 ms  xpc_connection_send_message()
 16212 ms     | dispatch_mach_send_with_result()
           /* TID 0xf41b */
 16213 ms  __sfvwrite()
           /* TID 0xac4b */
 16214 ms  xpc_connection_send_message()
 16214 ms     | dispatch_mach_send_with_result()
           /* TID 0xf41b */
 16214 ms  __sfvwrite()
 16214 ms  __sfvwrite()
           /* TID 0xa81f */
 16214 ms  mach_msg_overwrite()
           /* TID 0xac4b */
 16214 ms  __sfvwrite()
 16214 ms  __sfvwrite()
 16214 ms  __sfvwrite()
 16214 ms  __sfvwrite()
 16214 ms  __sfvwrite()
 16214 ms  __sfvwrite()
 16214 ms  __sfvwrite()
 16214 ms  __sfvwrite()
 16214 ms  __sfvwrite()
 16215 ms  av_readwrite_dispatch_queue_read()
 16215 ms  xpc_connection_send_message()
 16215 ms     | dispatch_mach_send_with_result()
           /* TID 0xf41b */
 16215 ms  av_readwrite_dispatch_queue_read()
 16215 ms  av_readwrite_dispatch_queue_read()
 16215 ms  __sfvwrite()
 16215 ms  __sfvwrite()
 16215 ms  __sfvwrite()
 16216 ms  __sfvwrite()
 16216 ms  __sfvwrite()
 16216 ms  __sfvwrite()
 16217 ms  av_readwrite_dispatch_queue_read()
 16217 ms  av_readwrite_dispatch_queue_read()
 16217 ms  __sfvwrite()
 16217 ms  __sfvwrite()
 16217 ms  __sfvwrite()
 16217 ms  __sfvwrite()
 16217 ms  __sfvwrite()
 16217 ms  __sfvwrite()
 16218 ms  av_readwrite_dispatch_queue_read()
 16218 ms  av_readwrite_dispatch_queue_read()
 16218 ms  __sfvwrite()
 16218 ms  __sfvwrite()
 16218 ms  __sfvwrite()
 16218 ms  __sfvwrite()
 16219 ms  __sfvwrite()
 16219 ms  __sfvwrite()
 16219 ms  av_readwrite_dispatch_queue_read()
 16219 ms  av_readwrite_dispatch_queue_read()
 16219 ms  __sfvwrite()
 16219 ms  __sfvwrite()
 16219 ms  __sfvwrite()
 16219 ms  __sfvwrite()
 16220 ms  __sfvwrite()
 16220 ms  __sfvwrite()
 16220 ms  av_readwrite_dispatch_queue_read()
 16220 ms  av_readwrite_dispatch_queue_read()
 16220 ms  av_readwrite_dispatch_queue_read()
 16220 ms  av_readwrite_dispatch_queue_read()
 16221 ms  __sfvwrite()
 16221 ms  __sfvwrite()
 16221 ms  __sfvwrite()
 16221 ms  __sfvwrite()
 16221 ms  __sfvwrite()
 16221 ms  __sfvwrite()
 16222 ms  av_readwrite_dispatch_queue_read()
 16222 ms  av_readwrite_dispatch_queue_read()
 16222 ms  __sfvwrite()
 16222 ms  __sfvwrite()
 16222 ms  __sfvwrite()
 16222 ms  __sfvwrite()
 16222 ms  __sfvwrite()
 16222 ms  __sfvwrite()
 16223 ms  av_readwrite_dispatch_queue_read()
 16223 ms  av_readwrite_dispatch_queue_read()
 16223 ms  __sfvwrite()
 16223 ms  __sfvwrite()
 16223 ms  __sfvwrite()
 16223 ms  __sfvwrite()
 16223 ms  __sfvwrite()
 16223 ms  __sfvwrite()
 16224 ms  av_readwrite_dispatch_queue_read()
 16224 ms  av_readwrite_dispatch_queue_read()
 16224 ms  __sfvwrite()
 16224 ms  __sfvwrite()
 16224 ms  __sfvwrite()
 16224 ms  __sfvwrite()
 16225 ms  av_readwrite_dispatch_queue_read()
 16225 ms     | av_readwrite_dispatch_queue_read()
 16225 ms     | xpc_connection_send_message_with_reply_sync()
 16225 ms     |    | dispatch_mach_send_with_result_and_wait_for_reply()
 16225 ms     |    |    | mach_msg_overwrite()
 16225 ms  __sfvwrite()
 16225 ms  __sfvwrite()
 16226 ms  av_readwrite_dispatch_queue_read()
 16226 ms  av_readwrite_dispatch_queue_read()
 16227 ms  __sfvwrite()
 16227 ms  __sfvwrite()
 16227 ms  __sfvwrite()
 16227 ms  __sfvwrite()
 16227 ms  __sfvwrite()
 16227 ms  __sfvwrite()
 16227 ms  av_readwrite_dispatch_queue_read()
 16227 ms  av_readwrite_dispatch_queue_read()
 16227 ms  __sfvwrite()
 16227 ms  __sfvwrite()
 16227 ms  __sfvwrite()
 16227 ms  __sfvwrite()
 16228 ms  __sfvwrite()
 16228 ms  __sfvwrite()
 16228 ms  av_readwrite_dispatch_queue_read()
 16228 ms  av_readwrite_dispatch_queue_read()
 16228 ms  __sfvwrite()
 16228 ms  __sfvwrite()
 16228 ms  __sfvwrite()
 16228 ms  __sfvwrite()
 16229 ms  av_readwrite_dispatch_queue_read()
 16229 ms     | av_readwrite_dispatch_queue_read()
 16229 ms     | xpc_connection_send_message_with_reply_sync()
 16229 ms     |    | dispatch_mach_send_with_result_and_wait_for_reply()
 16229 ms     |    |    | mach_msg_overwrite()
 16229 ms  __sfvwrite()
 16229 ms  __sfvwrite()
 16230 ms  av_readwrite_dispatch_queue_read()
 16230 ms  av_readwrite_dispatch_queue_read()
           /* TID 0x103 */
 16230 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 16230 ms  __sfvwrite()
 16230 ms  __sfvwrite()
           /* TID 0x103 */
 16230 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 16230 ms  __sfvwrite()
 16230 ms  __sfvwrite()
 16230 ms  __sfvwrite()
 16230 ms  __sfvwrite()
 16230 ms  __sfvwrite()
 16230 ms  __sfvwrite()
           /* TID 0xf41b */
 16231 ms  __sfvwrite()
 16231 ms  __sfvwrite()
           /* TID 0xee13 */
 16231 ms  __sfvwrite()
 16231 ms  __sfvwrite()
 16231 ms  __sfvwrite()
 16231 ms  __sfvwrite()
 16231 ms  __sfvwrite()
 16231 ms  __sfvwrite()
 16231 ms  __sfvwrite()
 16231 ms  __sfvwrite()
 16231 ms  __sfvwrite()
 16231 ms  __sfvwrite()
 16231 ms  __sfvwrite()
 16231 ms  __sfvwrite()
 16231 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 16231 ms  __sfvwrite()
 16231 ms  __sfvwrite()
 16232 ms  av_readwrite_dispatch_queue_read()
 16232 ms  av_readwrite_dispatch_queue_read()
 16232 ms  __sfvwrite()
 16232 ms  __sfvwrite()
 16232 ms  __sfvwrite()
 16232 ms  __sfvwrite()
 16232 ms  __sfvwrite()
 16232 ms  __sfvwrite()
 16232 ms  av_readwrite_dispatch_queue_read()
 16232 ms  av_readwrite_dispatch_queue_read()
 16233 ms  __sfvwrite()
 16233 ms  __sfvwrite()
 16233 ms  __sfvwrite()
 16233 ms  __sfvwrite()
 16233 ms  __sfvwrite()
 16233 ms  __sfvwrite()
 16233 ms  av_readwrite_dispatch_queue_read()
 16233 ms  av_readwrite_dispatch_queue_read()
 16233 ms  __sfvwrite()
 16233 ms  __sfvwrite()
 16233 ms  __sfvwrite()
 16233 ms  __sfvwrite()
 16234 ms  __sfvwrite()
 16234 ms  __sfvwrite()
 16234 ms  av_readwrite_dispatch_queue_read()
 16234 ms  av_readwrite_dispatch_queue_read()
 16234 ms  __sfvwrite()
 16234 ms  __sfvwrite()
 16235 ms  __sfvwrite()
 16235 ms  __sfvwrite()
 16235 ms  __sfvwrite()
 16235 ms  __sfvwrite()
 16235 ms  av_readwrite_dispatch_queue_read()
 16235 ms  av_readwrite_dispatch_queue_read()
 16235 ms  __sfvwrite()
 16235 ms  __sfvwrite()
 16236 ms  __sfvwrite()
 16236 ms  __sfvwrite()
 16236 ms  av_readwrite_dispatch_queue_read()
 16236 ms     | av_readwrite_dispatch_queue_read()
 16236 ms     | xpc_connection_send_message_with_reply_sync()
 16236 ms     |    | dispatch_mach_send_with_result_and_wait_for_reply()
 16236 ms     |    |    | mach_msg_overwrite()
 16237 ms  __sfvwrite()
 16237 ms  __sfvwrite()
 16237 ms  av_readwrite_dispatch_queue_read()
 16237 ms  av_readwrite_dispatch_queue_read()
 16237 ms  __sfvwrite()
 16237 ms  __sfvwrite()
 16237 ms  __sfvwrite()
 16237 ms  __sfvwrite()
 16238 ms  av_readwrite_dispatch_queue_read()
 16238 ms     | av_readwrite_dispatch_queue_read()
 16238 ms     | xpc_connection_send_message_with_reply_sync()
 16238 ms     |    | dispatch_mach_send_with_result_and_wait_for_reply()
 16238 ms     |    |    | mach_msg_overwrite()
 16238 ms  __sfvwrite()
 16238 ms  __sfvwrite()
 16239 ms  av_readwrite_dispatch_queue_read()
 16239 ms  av_readwrite_dispatch_queue_read()
 16239 ms  __sfvwrite()
 16239 ms  __sfvwrite()
 16239 ms  __sfvwrite()
 16239 ms  __sfvwrite()
 16239 ms  __sfvwrite()
 16239 ms  __sfvwrite()
 16239 ms  av_readwrite_dispatch_queue_read()
 16240 ms  av_readwrite_dispatch_queue_read()
 16240 ms  __sfvwrite()
 16240 ms  __sfvwrite()
 16240 ms  __sfvwrite()
 16240 ms  __sfvwrite()
 16240 ms  __sfvwrite()
 16240 ms  __sfvwrite()
 16243 ms  av_readwrite_dispatch_queue_read()
 16243 ms  av_readwrite_dispatch_queue_read()
 16243 ms  __sfvwrite()
 16243 ms  __sfvwrite()
 16243 ms  __sfvwrite()
 16243 ms  __sfvwrite()
 16243 ms  __sfvwrite()
 16243 ms  __sfvwrite()
 16244 ms  av_readwrite_dispatch_queue_read()
 16244 ms  av_readwrite_dispatch_queue_read()
 16244 ms  __sfvwrite()
 16244 ms  __sfvwrite()
 16244 ms  __sfvwrite()
 16244 ms  __sfvwrite()
 16244 ms  __sfvwrite()
 16244 ms  __sfvwrite()
 16244 ms  av_readwrite_dispatch_queue_read()
 16244 ms  av_readwrite_dispatch_queue_read()
 16244 ms  av_readwrite_dispatch_queue_read()
 16244 ms  av_readwrite_dispatch_queue_read()
 16245 ms  __sfvwrite()
 16245 ms  __sfvwrite()
 16245 ms  __sfvwrite()
 16245 ms  __sfvwrite()
 16245 ms  __sfvwrite()
 16245 ms  __sfvwrite()
 16247 ms  av_readwrite_dispatch_queue_read()
 16247 ms  av_readwrite_dispatch_queue_read()
 16247 ms  __sfvwrite()
 16247 ms  __sfvwrite()
 16247 ms  __sfvwrite()
 16247 ms  __sfvwrite()
 16248 ms  __sfvwrite()
 16248 ms  __sfvwrite()
 16248 ms  av_readwrite_dispatch_queue_read()
 16248 ms  av_readwrite_dispatch_queue_read()
           /* TID 0x103 */
 16248 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 16248 ms  __sfvwrite()
 16248 ms  __sfvwrite()
 16248 ms  __sfvwrite()
 16248 ms  __sfvwrite()
           /* TID 0xac4b */
 16248 ms  __sfvwrite()
           /* TID 0x103 */
 16248 ms  mach_msg_overwrite()
           /* TID 0xac4b */
 16249 ms  __sfvwrite()
 16249 ms  __sfvwrite()
 16249 ms  __sfvwrite()
 16249 ms  __sfvwrite()
 16249 ms  __sfvwrite()
 16249 ms  __sfvwrite()
 16249 ms  __sfvwrite()
 16249 ms  __sfvwrite()
           /* TID 0xf41b */
 16249 ms  __sfvwrite()
 16249 ms  __sfvwrite()
 16249 ms  av_readwrite_dispatch_queue_read()
 16249 ms  av_readwrite_dispatch_queue_read()
 16249 ms  __sfvwrite()
 16249 ms  __sfvwrite()
 16249 ms  __sfvwrite()
 16249 ms  __sfvwrite()
 16250 ms  __sfvwrite()
 16250 ms  __sfvwrite()
 16250 ms  av_readwrite_dispatch_queue_read()
 16250 ms  av_readwrite_dispatch_queue_read()
 16250 ms  __sfvwrite()
 16250 ms  __sfvwrite()
 16250 ms  __sfvwrite()
 16250 ms  __sfvwrite()
 16251 ms  __sfvwrite()
 16251 ms  __sfvwrite()
 16251 ms  av_readwrite_dispatch_queue_read()
 16251 ms  av_readwrite_dispatch_queue_read()
 16251 ms  __sfvwrite()
 16251 ms  __sfvwrite()
 16251 ms  __sfvwrite()
 16251 ms  __sfvwrite()
 16251 ms  __sfvwrite()
 16251 ms  __sfvwrite()
 16252 ms  av_readwrite_dispatch_queue_read()
 16252 ms  av_readwrite_dispatch_queue_read()
 16252 ms  __sfvwrite()
 16252 ms  __sfvwrite()
 16252 ms  __sfvwrite()
 16252 ms  __sfvwrite()
 16252 ms  __sfvwrite()
 16252 ms  __sfvwrite()
 16253 ms  av_readwrite_dispatch_queue_read()
 16253 ms  av_readwrite_dispatch_queue_read()
 16253 ms  __sfvwrite()
 16253 ms  __sfvwrite()
 16253 ms  __sfvwrite()
 16253 ms  __sfvwrite()
 16254 ms  __sfvwrite()
 16254 ms  __sfvwrite()
 16254 ms  av_readwrite_dispatch_queue_read()
 16254 ms  av_readwrite_dispatch_queue_read()
 16255 ms  __sfvwrite()
 16255 ms  __sfvwrite()
 16255 ms  __sfvwrite()
 16255 ms  __sfvwrite()
 16255 ms  __sfvwrite()
 16255 ms  __sfvwrite()
 16255 ms  av_readwrite_dispatch_queue_read()
 16255 ms  av_readwrite_dispatch_queue_read()
 16255 ms  __sfvwrite()
 16256 ms  __sfvwrite()
 16256 ms  __sfvwrite()
 16256 ms  __sfvwrite()
 16256 ms  __sfvwrite()
 16256 ms  __sfvwrite()
 16257 ms  av_readwrite_dispatch_queue_read()
 16257 ms  av_readwrite_dispatch_queue_read()
 16257 ms  __sfvwrite()
 16257 ms  __sfvwrite()
 16257 ms  __sfvwrite()
 16257 ms  __sfvwrite()
 16258 ms  __sfvwrite()
 16258 ms  __sfvwrite()
 16258 ms  av_readwrite_dispatch_queue_read()
 16258 ms  av_readwrite_dispatch_queue_read()
 16258 ms  __sfvwrite()
 16258 ms  __sfvwrite()
 16258 ms  __sfvwrite()
 16258 ms  __sfvwrite()
 16259 ms  __sfvwrite()
 16259 ms  __sfvwrite()
 16259 ms  av_readwrite_dispatch_queue_read()
 16259 ms  av_readwrite_dispatch_queue_read()
 16259 ms  __sfvwrite()
 16259 ms  __sfvwrite()
 16259 ms  __sfvwrite()
 16259 ms  __sfvwrite()
           /* TID 0x103 */
 16259 ms  mach_msg_overwrite()
 16259 ms  mach_msg_overwrite()
           /* TID 0xac4b */
 16260 ms  __sfvwrite()
           /* TID 0xf41b */
 16260 ms  __sfvwrite()
 16260 ms  __sfvwrite()
           /* TID 0xac4b */
 16260 ms  __sfvwrite()
 16260 ms  __sfvwrite()
 16260 ms  __sfvwrite()
 16260 ms  __sfvwrite()
 16260 ms  __sfvwrite()
 16260 ms  __sfvwrite()
 16260 ms  __sfvwrite()
 16260 ms  __sfvwrite()
           /* TID 0xf41b */
 16260 ms  av_readwrite_dispatch_queue_read()
 16260 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xac4b */
 16260 ms  __sfvwrite()
           /* TID 0xf41b */
 16260 ms  __sfvwrite()
 16260 ms  __sfvwrite()
 16260 ms  __sfvwrite()
 16260 ms  __sfvwrite()
           /* TID 0xac4b */
 16260 ms  av_readwrite_dispatch_queue_read()
 16260 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 16260 ms  __sfvwrite()
 16260 ms  __sfvwrite()
 16261 ms  av_readwrite_dispatch_queue_read()
 16261 ms  av_readwrite_dispatch_queue_read()
 16261 ms  __sfvwrite()
 16261 ms  __sfvwrite()
 16261 ms  __sfvwrite()
           /* TID 0xac4b */
 16261 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 16261 ms  __sfvwrite()
           /* TID 0xac4b */
 16261 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 16261 ms  __sfvwrite()
 16261 ms  __sfvwrite()
 16262 ms  av_readwrite_dispatch_queue_read()
 16262 ms  av_readwrite_dispatch_queue_read()
 16262 ms  __sfvwrite()
 16262 ms  __sfvwrite()
 16262 ms  __sfvwrite()
 16262 ms  __sfvwrite()
 16262 ms  __sfvwrite()
 16262 ms  __sfvwrite()
 16263 ms  av_readwrite_dispatch_queue_read()
 16263 ms  av_readwrite_dispatch_queue_read()
 16263 ms  __sfvwrite()
 16263 ms  __sfvwrite()
 16263 ms  __sfvwrite()
 16263 ms  __sfvwrite()
 16263 ms  __sfvwrite()
 16263 ms  __sfvwrite()
 16263 ms  av_readwrite_dispatch_queue_read()
 16263 ms  av_readwrite_dispatch_queue_read()
 16264 ms  __sfvwrite()
 16264 ms  __sfvwrite()
 16264 ms  __sfvwrite()
 16264 ms  __sfvwrite()
 16264 ms  __sfvwrite()
 16264 ms  __sfvwrite()
 16265 ms  av_readwrite_dispatch_queue_read()
 16265 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xee13 */
 16265 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 16265 ms  __sfvwrite()
 16265 ms  __sfvwrite()
           /* TID 0xac4b */
 16265 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 16265 ms  __sfvwrite()
 16265 ms  __sfvwrite()
 16265 ms  __sfvwrite()
 16265 ms  __sfvwrite()
           /* TID 0xee13 */
 16265 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 16266 ms  av_readwrite_dispatch_queue_read()
 16266 ms  av_readwrite_dispatch_queue_read()
 16266 ms  __sfvwrite()
 16266 ms  __sfvwrite()
 16266 ms  __sfvwrite()
           /* TID 0xee13 */
 16266 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 16266 ms  __sfvwrite()
 16266 ms  av_readwrite_dispatch_queue_read()
 16266 ms     | av_readwrite_dispatch_queue_read()
 16267 ms     | xpc_connection_send_message_with_reply_sync()
 16267 ms     |    | dispatch_mach_send_with_result_and_wait_for_reply()
 16267 ms     |    |    | mach_msg_overwrite()
 16267 ms  __sfvwrite()
 16267 ms  __sfvwrite()
           /* TID 0xac4b */
 16267 ms  av_readwrite_dispatch_queue_read()
 16267 ms  __sfvwrite()
 16268 ms  av_readwrite_dispatch_queue_read()
 16268 ms  __sfvwrite()
 16268 ms  __sfvwrite()
 16268 ms  __sfvwrite()
 16268 ms  __sfvwrite()
 16268 ms  __sfvwrite()
 16268 ms  __sfvwrite()
 16268 ms  __sfvwrite()
 16268 ms  __sfvwrite()
 16268 ms  __sfvwrite()
 16268 ms  __sfvwrite()
 16268 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xee13 */
 16268 ms     | __sfvwrite()
 16268 ms  av_readwrite_dispatch_queue_read()
 16268 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xac4b */
 16268 ms  __sfvwrite()
 16268 ms  __sfvwrite()
 16268 ms  __sfvwrite()
 16268 ms  __sfvwrite()
 16268 ms  __sfvwrite()
 16268 ms  __sfvwrite()
 16268 ms  __sfvwrite()
 16268 ms  __sfvwrite()
 16269 ms  __sfvwrite()
 16269 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xee13 */
 16269 ms  mach_msg_overwrite()
 16269 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 16269 ms  av_readwrite_dispatch_queue_read()
 16269 ms  av_readwrite_dispatch_queue_read()
 16269 ms  av_readwrite_dispatch_queue_read()
 16269 ms  av_readwrite_dispatch_queue_read()
 16269 ms  av_readwrite_dispatch_queue_read()
 16269 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xee13 */
 16269 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 16269 ms  __sfvwrite()
 16269 ms  __sfvwrite()
 16269 ms  __sfvwrite()
 16269 ms  __sfvwrite()
 16270 ms  __sfvwrite()
 16270 ms  __sfvwrite()
 16270 ms  av_readwrite_dispatch_queue_read()
 16270 ms  av_readwrite_dispatch_queue_read()
 16270 ms  __sfvwrite()
 16270 ms  __sfvwrite()
 16270 ms  __sfvwrite()
 16270 ms  __sfvwrite()
 16271 ms  __sfvwrite()
 16271 ms  __sfvwrite()
 16271 ms  av_readwrite_dispatch_queue_read()
 16271 ms  av_readwrite_dispatch_queue_read()
 16271 ms  __sfvwrite()
 16271 ms  __sfvwrite()
 16271 ms  __sfvwrite()
 16271 ms  __sfvwrite()
 16272 ms  __sfvwrite()
 16272 ms  __sfvwrite()
 16272 ms  av_readwrite_dispatch_queue_read()
 16272 ms  av_readwrite_dispatch_queue_read()
 16272 ms  __sfvwrite()
 16272 ms  __sfvwrite()
 16272 ms  __sfvwrite()
 16272 ms  __sfvwrite()
 16272 ms  __sfvwrite()
 16272 ms  __sfvwrite()
 16273 ms  av_readwrite_dispatch_queue_read()
 16273 ms  av_readwrite_dispatch_queue_read()
 16273 ms  __sfvwrite()
 16273 ms  __sfvwrite()
 16273 ms  __sfvwrite()
 16273 ms  __sfvwrite()
 16273 ms  __sfvwrite()
 16273 ms  __sfvwrite()
 16274 ms  av_readwrite_dispatch_queue_read()
 16274 ms  av_readwrite_dispatch_queue_read()
 16274 ms  __sfvwrite()
 16274 ms  __sfvwrite()
 16274 ms  __sfvwrite()
 16274 ms  __sfvwrite()
 16274 ms  av_readwrite_dispatch_queue_read()
 16274 ms  av_readwrite_dispatch_queue_read()
 16274 ms  av_readwrite_dispatch_queue_read()
 16274 ms  __sfvwrite()
 16274 ms  __sfvwrite()
 16274 ms  av_readwrite_dispatch_queue_read()
 16274 ms  av_readwrite_dispatch_queue_read()
 16274 ms  __sfvwrite()
 16274 ms  __sfvwrite()
 16274 ms  __sfvwrite()
 16274 ms  __sfvwrite()
 16275 ms  __sfvwrite()
 16275 ms  __sfvwrite()
 16275 ms  av_readwrite_dispatch_queue_read()
 16275 ms  av_readwrite_dispatch_queue_read()
 16275 ms  __sfvwrite()
 16275 ms  __sfvwrite()
 16275 ms  __sfvwrite()
 16275 ms  __sfvwrite()
 16276 ms  __sfvwrite()
 16276 ms  __sfvwrite()
 16276 ms  av_readwrite_dispatch_queue_read()
 16276 ms  av_readwrite_dispatch_queue_read()
 16276 ms  __sfvwrite()
 16276 ms  __sfvwrite()
 16276 ms  __sfvwrite()
 16276 ms  __sfvwrite()
 16277 ms  __sfvwrite()
 16277 ms  __sfvwrite()
 16277 ms  av_readwrite_dispatch_queue_read()
 16277 ms  av_readwrite_dispatch_queue_read()
 16277 ms  __sfvwrite()
 16277 ms  __sfvwrite()
 16277 ms  __sfvwrite()
 16277 ms  __sfvwrite()
 16278 ms  __sfvwrite()
 16278 ms  __sfvwrite()
 16278 ms  av_readwrite_dispatch_queue_read()
 16278 ms  av_readwrite_dispatch_queue_read()
 16278 ms  __sfvwrite()
 16278 ms  __sfvwrite()
 16278 ms  __sfvwrite()
 16278 ms  __sfvwrite()
 16279 ms  __sfvwrite()
 16279 ms  __sfvwrite()
 16279 ms  av_readwrite_dispatch_queue_read()
 16280 ms  av_readwrite_dispatch_queue_read()
 16280 ms  __sfvwrite()
 16280 ms  __sfvwrite()
 16280 ms  __sfvwrite()
 16280 ms  __sfvwrite()
 16280 ms  __sfvwrite()
 16280 ms  __sfvwrite()
 16280 ms  av_readwrite_dispatch_queue_read()
 16280 ms  av_readwrite_dispatch_queue_read()
 16280 ms  __sfvwrite()
 16280 ms  __sfvwrite()
 16280 ms  __sfvwrite()
 16280 ms  __sfvwrite()
 16281 ms  __sfvwrite()
 16281 ms  __sfvwrite()
 16281 ms  av_readwrite_dispatch_queue_read()
 16281 ms  av_readwrite_dispatch_queue_read()
 16281 ms  __sfvwrite()
 16281 ms  __sfvwrite()
 16281 ms  __sfvwrite()
 16281 ms  __sfvwrite()
 16282 ms  __sfvwrite()
 16282 ms  __sfvwrite()
 16282 ms  av_readwrite_dispatch_queue_read()
 16282 ms  av_readwrite_dispatch_queue_read()
 16282 ms  av_readwrite_dispatch_queue_read()
 16282 ms  av_readwrite_dispatch_queue_read()
 16282 ms  __sfvwrite()
 16282 ms  __sfvwrite()
 16282 ms  __sfvwrite()
 16282 ms  __sfvwrite()
 16283 ms  __sfvwrite()
 16283 ms  __sfvwrite()
 16283 ms  av_readwrite_dispatch_queue_read()
 16283 ms  av_readwrite_dispatch_queue_read()
 16283 ms  __sfvwrite()
 16283 ms  __sfvwrite()
 16283 ms  __sfvwrite()
 16283 ms  __sfvwrite()
 16283 ms  __sfvwrite()
 16283 ms  __sfvwrite()
 16284 ms  av_readwrite_dispatch_queue_read()
 16284 ms  av_readwrite_dispatch_queue_read()
 16284 ms  __sfvwrite()
 16284 ms  __sfvwrite()
 16284 ms  __sfvwrite()
 16284 ms  __sfvwrite()
 16285 ms  __sfvwrite()
 16285 ms  __sfvwrite()
 16285 ms  av_readwrite_dispatch_queue_read()
 16285 ms  av_readwrite_dispatch_queue_read()
 16285 ms  __sfvwrite()
 16285 ms  __sfvwrite()
 16285 ms  __sfvwrite()
 16285 ms  __sfvwrite()
 16286 ms  __sfvwrite()
 16286 ms  __sfvwrite()
 16287 ms  av_readwrite_dispatch_queue_read()
 16287 ms  av_readwrite_dispatch_queue_read()
 16287 ms  __sfvwrite()
 16287 ms  __sfvwrite()
 16287 ms  __sfvwrite()
 16287 ms  __sfvwrite()
 16287 ms  __sfvwrite()
 16287 ms  __sfvwrite()
 16288 ms  av_readwrite_dispatch_queue_read()
 16288 ms  av_readwrite_dispatch_queue_read()
 16288 ms  __sfvwrite()
 16288 ms  __sfvwrite()
 16288 ms  __sfvwrite()
 16288 ms  __sfvwrite()
 16289 ms  __sfvwrite()
 16289 ms  __sfvwrite()
 16289 ms  av_readwrite_dispatch_queue_read()
 16289 ms  av_readwrite_dispatch_queue_read()
 16289 ms  __sfvwrite()
 16289 ms  __sfvwrite()
 16289 ms  __sfvwrite()
 16289 ms  __sfvwrite()
 16290 ms  __sfvwrite()
 16290 ms  __sfvwrite()
           /* TID 0x103 */
 16290 ms  mach_msg_overwrite()
 16290 ms  mach_msg_overwrite()
           /* TID 0xac4b */
 16290 ms  __sfvwrite()
 16290 ms  __sfvwrite()
 16290 ms  __sfvwrite()
 16290 ms  __sfvwrite()
 16290 ms  __sfvwrite()
 16290 ms  __sfvwrite()
 16290 ms  __sfvwrite()
 16290 ms  __sfvwrite()
 16290 ms  __sfvwrite()
           /* TID 0xf41b */
 16291 ms  av_readwrite_dispatch_queue_read()
 16291 ms  av_readwrite_dispatch_queue_read()
 16291 ms  __sfvwrite()
 16291 ms  __sfvwrite()
 16291 ms  __sfvwrite()
 16291 ms  __sfvwrite()
 16292 ms  __sfvwrite()
 16292 ms  __sfvwrite()
 16292 ms  av_readwrite_dispatch_queue_read()
 16292 ms  av_readwrite_dispatch_queue_read()
 16292 ms  __sfvwrite()
 16292 ms  __sfvwrite()
 16292 ms  __sfvwrite()
 16292 ms  __sfvwrite()
 16292 ms  __sfvwrite()
 16292 ms  __sfvwrite()
 16293 ms  av_readwrite_dispatch_queue_read()
 16293 ms  av_readwrite_dispatch_queue_read()
 16293 ms  __sfvwrite()
 16293 ms  __sfvwrite()
 16293 ms  __sfvwrite()
 16293 ms  __sfvwrite()
 16293 ms  av_readwrite_dispatch_queue_read()
 16293 ms     | av_readwrite_dispatch_queue_read()
 16293 ms     | xpc_connection_send_message_with_reply_sync()
 16293 ms     |    | dispatch_mach_send_with_result_and_wait_for_reply()
 16293 ms     |    |    | mach_msg_overwrite()
 16297 ms  __sfvwrite()
 16297 ms  __sfvwrite()
 16298 ms  av_readwrite_dispatch_queue_read()
 16298 ms  av_readwrite_dispatch_queue_read()
 16298 ms  __sfvwrite()
 16298 ms  __sfvwrite()
 16298 ms  __sfvwrite()
 16298 ms  __sfvwrite()
 16299 ms  __sfvwrite()
 16299 ms  __sfvwrite()
 16299 ms  av_readwrite_dispatch_queue_read()
 16299 ms  av_readwrite_dispatch_queue_read()
 16299 ms  __sfvwrite()
 16299 ms  __sfvwrite()
 16299 ms  __sfvwrite()
 16299 ms  __sfvwrite()
 16300 ms  __sfvwrite()
 16300 ms  __sfvwrite()
 16300 ms  av_readwrite_dispatch_queue_read()
 16300 ms  av_readwrite_dispatch_queue_read()
 16300 ms  __sfvwrite()
 16300 ms  __sfvwrite()
 16300 ms  __sfvwrite()
 16300 ms  __sfvwrite()
 16301 ms  __sfvwrite()
 16301 ms  __sfvwrite()
           /* TID 0x103 */
 16301 ms  mach_msg_overwrite()
 16301 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 16301 ms  __sfvwrite()
           /* TID 0xf41b */
 16301 ms  av_readwrite_dispatch_queue_read()
 16301 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xee13 */
 16301 ms  __sfvwrite()
 16301 ms  __sfvwrite()
 16301 ms  __sfvwrite()
 16301 ms  __sfvwrite()
 16301 ms  __sfvwrite()
 16301 ms  __sfvwrite()
           /* TID 0xf41b */
 16301 ms  __sfvwrite()
 16301 ms  __sfvwrite()
           /* TID 0xee13 */
 16301 ms  __sfvwrite()
 16301 ms  __sfvwrite()
           /* TID 0xf41b */
 16301 ms  __sfvwrite()
 16301 ms  __sfvwrite()
           /* TID 0xac4b */
 16302 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xee13 */
 16302 ms  __sfvwrite()
 16302 ms  __sfvwrite()
 16302 ms  __sfvwrite()
 16302 ms  __sfvwrite()
 16302 ms  __sfvwrite()
 16302 ms  __sfvwrite()
 16302 ms  __sfvwrite()
           /* TID 0xa81f */
 16302 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 16302 ms  __sfvwrite()
           /* TID 0xa81f */
 16302 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xee13 */
 16302 ms  __sfvwrite()
 16302 ms  __sfvwrite()
           /* TID 0xf41b */
 16302 ms  __sfvwrite()
           /* TID 0xee13 */
 16302 ms  av_readwrite_dispatch_queue_read()
 16302 ms     | mach_msg_overwrite()
           /* TID 0xf41b */
 16302 ms  av_readwrite_dispatch_queue_read()
 16302 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xac4b */
 16302 ms  __sfvwrite()
           /* TID 0xf41b */
 16303 ms  __sfvwrite()
 16303 ms  __sfvwrite()
           /* TID 0xac4b */
 16303 ms  __sfvwrite()
 16303 ms  __sfvwrite()
 16303 ms  __sfvwrite()
 16303 ms  __sfvwrite()
 16303 ms  __sfvwrite()
 16303 ms  __sfvwrite()
 16303 ms  __sfvwrite()
 16303 ms  __sfvwrite()
 16303 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 16303 ms  __sfvwrite()
 16303 ms  __sfvwrite()
 16303 ms  __sfvwrite()
 16303 ms  __sfvwrite()
 16304 ms  av_readwrite_dispatch_queue_read()
 16304 ms  av_readwrite_dispatch_queue_read()
 16304 ms  __sfvwrite()
 16304 ms  __sfvwrite()
 16304 ms  __sfvwrite()
 16304 ms  __sfvwrite()
 16304 ms  __sfvwrite()
 16304 ms  __sfvwrite()
 16305 ms  av_readwrite_dispatch_queue_read()
 16305 ms  av_readwrite_dispatch_queue_read()
 16305 ms  __sfvwrite()
 16305 ms  __sfvwrite()
 16305 ms  __sfvwrite()
 16305 ms  __sfvwrite()
 16305 ms  __sfvwrite()
 16305 ms  __sfvwrite()
 16306 ms  av_readwrite_dispatch_queue_read()
 16306 ms  av_readwrite_dispatch_queue_read()
 16306 ms  __sfvwrite()
 16306 ms  __sfvwrite()
 16306 ms  __sfvwrite()
 16306 ms  __sfvwrite()
 16306 ms  __sfvwrite()
 16306 ms  __sfvwrite()
 16307 ms  av_readwrite_dispatch_queue_read()
 16307 ms  av_readwrite_dispatch_queue_read()
 16307 ms  __sfvwrite()
 16307 ms  __sfvwrite()
 16307 ms  __sfvwrite()
 16307 ms  __sfvwrite()
 16308 ms  __sfvwrite()
 16308 ms  __sfvwrite()
 16308 ms  av_readwrite_dispatch_queue_read()
 16308 ms  av_readwrite_dispatch_queue_read()
 16308 ms  __sfvwrite()
 16308 ms  __sfvwrite()
 16308 ms  __sfvwrite()
 16308 ms  __sfvwrite()
 16308 ms  __sfvwrite()
 16308 ms  __sfvwrite()
 16309 ms  av_readwrite_dispatch_queue_read()
 16309 ms  av_readwrite_dispatch_queue_read()
 16309 ms  __sfvwrite()
 16309 ms  __sfvwrite()
 16309 ms  __sfvwrite()
 16309 ms  __sfvwrite()
 16309 ms  __sfvwrite()
 16309 ms  __sfvwrite()
 16310 ms  av_readwrite_dispatch_queue_read()
 16310 ms  av_readwrite_dispatch_queue_read()
 16310 ms  __sfvwrite()
 16310 ms  __sfvwrite()
 16310 ms  __sfvwrite()
 16310 ms  __sfvwrite()
 16310 ms  __sfvwrite()
 16311 ms  __sfvwrite()
 16311 ms  av_readwrite_dispatch_queue_read()
 16311 ms  av_readwrite_dispatch_queue_read()
 16311 ms  __sfvwrite()
 16311 ms  __sfvwrite()
 16311 ms  __sfvwrite()
 16311 ms  __sfvwrite()
 16311 ms  __sfvwrite()
 16311 ms  __sfvwrite()
 16312 ms  av_readwrite_dispatch_queue_read()
 16312 ms  av_readwrite_dispatch_queue_read()
 16312 ms  __sfvwrite()
 16312 ms  __sfvwrite()
 16312 ms  __sfvwrite()
 16312 ms  __sfvwrite()
 16312 ms  __sfvwrite()
 16312 ms  __sfvwrite()
 16313 ms  av_readwrite_dispatch_queue_read()
 16313 ms  av_readwrite_dispatch_queue_read()
 16313 ms  __sfvwrite()
 16313 ms  __sfvwrite()
 16313 ms  __sfvwrite()
 16313 ms  __sfvwrite()
 16313 ms  __sfvwrite()
 16313 ms  __sfvwrite()
 16314 ms  av_readwrite_dispatch_queue_read()
 16314 ms  av_readwrite_dispatch_queue_read()
 16314 ms  __sfvwrite()
 16314 ms  __sfvwrite()
 16314 ms  __sfvwrite()
 16314 ms  __sfvwrite()
 16314 ms  __sfvwrite()
 16314 ms  __sfvwrite()
 16315 ms  av_readwrite_dispatch_queue_read()
 16315 ms  av_readwrite_dispatch_queue_read()
 16315 ms  __sfvwrite()
 16315 ms  __sfvwrite()
 16315 ms  __sfvwrite()
 16315 ms  __sfvwrite()
 16316 ms  __sfvwrite()
 16316 ms  __sfvwrite()
 16316 ms  av_readwrite_dispatch_queue_read()
 16316 ms  av_readwrite_dispatch_queue_read()
 16316 ms  __sfvwrite()
 16316 ms  __sfvwrite()
 16316 ms  __sfvwrite()
 16316 ms  __sfvwrite()
 16317 ms  __sfvwrite()
 16317 ms  __sfvwrite()
 16317 ms  av_readwrite_dispatch_queue_read()
 16317 ms  av_readwrite_dispatch_queue_read()
 16317 ms  __sfvwrite()
 16317 ms  __sfvwrite()
 16317 ms  __sfvwrite()
 16317 ms  __sfvwrite()
 16318 ms  __sfvwrite()
 16318 ms  __sfvwrite()
 16318 ms  av_readwrite_dispatch_queue_read()
 16318 ms  av_readwrite_dispatch_queue_read()
 16318 ms  __sfvwrite()
 16318 ms  __sfvwrite()
 16318 ms  __sfvwrite()
 16318 ms  __sfvwrite()
 16319 ms  __sfvwrite()
 16319 ms  __sfvwrite()
 16319 ms  av_readwrite_dispatch_queue_read()
 16319 ms  av_readwrite_dispatch_queue_read()
 16319 ms  __sfvwrite()
 16319 ms  __sfvwrite()
 16319 ms  __sfvwrite()
 16319 ms  __sfvwrite()
 16320 ms  __sfvwrite()
 16320 ms  __sfvwrite()
 16320 ms  av_readwrite_dispatch_queue_read()
 16320 ms  av_readwrite_dispatch_queue_read()
 16320 ms  __sfvwrite()
 16320 ms  __sfvwrite()
 16320 ms  __sfvwrite()
 16320 ms  __sfvwrite()
 16321 ms  __sfvwrite()
 16321 ms  __sfvwrite()
 16322 ms  av_readwrite_dispatch_queue_read()
 16322 ms  av_readwrite_dispatch_queue_read()
 16322 ms  __sfvwrite()
 16322 ms  __sfvwrite()
 16322 ms  __sfvwrite()
 16322 ms  __sfvwrite()
 16322 ms  __sfvwrite()
 16322 ms  __sfvwrite()
 16323 ms  av_readwrite_dispatch_queue_read()
 16323 ms  av_readwrite_dispatch_queue_read()
 16323 ms  __sfvwrite()
 16323 ms  __sfvwrite()
 16323 ms  __sfvwrite()
 16323 ms  __sfvwrite()
 16323 ms  __sfvwrite()
 16323 ms  __sfvwrite()
 16324 ms  av_readwrite_dispatch_queue_read()
 16324 ms  av_readwrite_dispatch_queue_read()
 16324 ms  __sfvwrite()
 16324 ms  __sfvwrite()
 16324 ms  __sfvwrite()
 16324 ms  __sfvwrite()
 16324 ms  __sfvwrite()
 16325 ms  __sfvwrite()
           /* TID 0x103 */
 16325 ms  mach_msg_overwrite()
 16325 ms  mach_msg_overwrite()
           /* TID 0xa81f */
 16325 ms  __sfvwrite()
 16325 ms  __sfvwrite()
 16325 ms  __sfvwrite()
 16325 ms  __sfvwrite()
 16325 ms  __sfvwrite()
 16325 ms  __sfvwrite()
 16325 ms  __sfvwrite()
 16325 ms  __sfvwrite()
 16325 ms  __sfvwrite()
           /* TID 0xf41b */
 16325 ms  av_readwrite_dispatch_queue_read()
 16325 ms  av_readwrite_dispatch_queue_read()
 16325 ms  av_readwrite_dispatch_queue_read()
 16325 ms  av_readwrite_dispatch_queue_read()
 16325 ms  __sfvwrite()
 16325 ms  __sfvwrite()
 16325 ms  __sfvwrite()
 16326 ms  __sfvwrite()
 16326 ms  av_readwrite_dispatch_queue_read()
 16326 ms     | av_readwrite_dispatch_queue_read()
 16326 ms     | xpc_connection_send_message_with_reply_sync()
 16326 ms     |    | dispatch_mach_send_with_result_and_wait_for_reply()
 16326 ms     |    |    | mach_msg_overwrite()
 16327 ms  __sfvwrite()
 16327 ms  __sfvwrite()
 16327 ms  av_readwrite_dispatch_queue_read()
 16327 ms  av_readwrite_dispatch_queue_read()
 16327 ms  __sfvwrite()
 16328 ms  __sfvwrite()
 16328 ms  __sfvwrite()
 16328 ms  __sfvwrite()
 16328 ms  __sfvwrite()
 16328 ms  __sfvwrite()
 16328 ms  av_readwrite_dispatch_queue_read()
 16328 ms  av_readwrite_dispatch_queue_read()
 16328 ms  __sfvwrite()
 16328 ms  __sfvwrite()
 16329 ms  __sfvwrite()
 16329 ms  __sfvwrite()
 16329 ms  __sfvwrite()
 16329 ms  __sfvwrite()
 16329 ms  av_readwrite_dispatch_queue_read()
 16329 ms  av_readwrite_dispatch_queue_read()
 16329 ms  __sfvwrite()
 16329 ms  __sfvwrite()
 16329 ms  __sfvwrite()
 16329 ms  __sfvwrite()
 16330 ms  __sfvwrite()
 16330 ms  __sfvwrite()
 16330 ms  av_readwrite_dispatch_queue_read()
 16330 ms  av_readwrite_dispatch_queue_read()
 16330 ms  __sfvwrite()
 16330 ms  __sfvwrite()
 16330 ms  __sfvwrite()
 16330 ms  __sfvwrite()
 16330 ms  __sfvwrite()
 16331 ms  __sfvwrite()
 16331 ms  av_readwrite_dispatch_queue_read()
 16331 ms  av_readwrite_dispatch_queue_read()
 16331 ms  __sfvwrite()
 16331 ms  __sfvwrite()
 16331 ms  __sfvwrite()
 16331 ms  __sfvwrite()
 16331 ms  __sfvwrite()
 16331 ms  __sfvwrite()
 16332 ms  av_readwrite_dispatch_queue_read()
 16332 ms  av_readwrite_dispatch_queue_read()
 16332 ms  __sfvwrite()
 16332 ms  __sfvwrite()
 16332 ms  __sfvwrite()
 16332 ms  __sfvwrite()
 16332 ms  __sfvwrite()
 16332 ms  __sfvwrite()
 16332 ms  av_readwrite_dispatch_queue_read()
 16332 ms  av_readwrite_dispatch_queue_read()
 16332 ms  __sfvwrite()
 16332 ms  __sfvwrite()
 16333 ms  __sfvwrite()
 16333 ms  __sfvwrite()
 16333 ms  __sfvwrite()
 16333 ms  __sfvwrite()
 16333 ms  av_readwrite_dispatch_queue_read()
 16333 ms  av_readwrite_dispatch_queue_read()
 16333 ms  __sfvwrite()
 16333 ms  __sfvwrite()
 16333 ms  __sfvwrite()
 16333 ms  __sfvwrite()
 16334 ms  __sfvwrite()
 16334 ms  __sfvwrite()
 16334 ms  av_readwrite_dispatch_queue_read()
 16334 ms  av_readwrite_dispatch_queue_read()
 16334 ms  __sfvwrite()
 16334 ms  __sfvwrite()
 16334 ms  __sfvwrite()
 16334 ms  __sfvwrite()
 16334 ms  __sfvwrite()
 16334 ms  __sfvwrite()
 16335 ms  av_readwrite_dispatch_queue_read()
 16335 ms  av_readwrite_dispatch_queue_read()
 16335 ms  __sfvwrite()
 16335 ms  __sfvwrite()
 16335 ms  __sfvwrite()
 16335 ms  __sfvwrite()
 16335 ms  __sfvwrite()
 16335 ms  __sfvwrite()
 16336 ms  av_readwrite_dispatch_queue_read()
 16336 ms  av_readwrite_dispatch_queue_read()
 16336 ms  __sfvwrite()
 16336 ms  __sfvwrite()
 16336 ms  __sfvwrite()
 16336 ms  __sfvwrite()
 16336 ms  __sfvwrite()
 16336 ms  __sfvwrite()
 16337 ms  av_readwrite_dispatch_queue_read()
 16337 ms  av_readwrite_dispatch_queue_read()
 16337 ms  __sfvwrite()
 16337 ms  __sfvwrite()
 16337 ms  __sfvwrite()
 16337 ms  __sfvwrite()
           /* TID 0x103 */
 16337 ms  mach_msg_overwrite()
 16337 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 16337 ms  __sfvwrite()
 16337 ms  __sfvwrite()
 16337 ms  __sfvwrite()
 16337 ms  __sfvwrite()
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
           /* TID 0xf41b */
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
           /* TID 0xee13 */
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
           /* TID 0xf41b */
 16338 ms  av_readwrite_dispatch_queue_read()
 16338 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xee13 */
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
           /* TID 0xf41b */
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
 16338 ms  __sfvwrite()
 16339 ms  __sfvwrite()
           /* TID 0xee13 */
 16339 ms  SecCertificateCopyiAPAuthCapabilities()
           /* TID 0xf41b */
 16339 ms  __sfvwrite()
 16339 ms  __sfvwrite()
           /* TID 0xa81f */
 16339 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xee13 */
 16339 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 16339 ms  av_readwrite_dispatch_queue_read()
 16339 ms  av_readwrite_dispatch_queue_read()
 16339 ms  __sfvwrite()
 16339 ms  __sfvwrite()
 16339 ms  __sfvwrite()
 16339 ms  __sfvwrite()
 16340 ms  __sfvwrite()
 16340 ms  __sfvwrite()
 16340 ms  av_readwrite_dispatch_queue_read()
 16340 ms  av_readwrite_dispatch_queue_read()
 16341 ms  __sfvwrite()
 16341 ms  __sfvwrite()
 16341 ms  __sfvwrite()
 16341 ms  __sfvwrite()
 16341 ms  __sfvwrite()
 16341 ms  __sfvwrite()
           /* TID 0xb113 */
 16341 ms  mach_msg_overwrite()
 16341 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 16341 ms  av_readwrite_dispatch_queue_read()
 16341 ms  av_readwrite_dispatch_queue_read()
 16341 ms  __sfvwrite()
 16341 ms  __sfvwrite()
 16342 ms  __sfvwrite()
 16342 ms  __sfvwrite()
 16342 ms  __sfvwrite()
 16342 ms  __sfvwrite()
           /* TID 0xb113 */
 16342 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 16342 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 16342 ms  av_readwrite_dispatch_queue_read()
 16342 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xb113 */
 16342 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 16342 ms  __sfvwrite()
 16342 ms  __sfvwrite()
           /* TID 0xee13 */
 16342 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 16342 ms  __sfvwrite()
 16343 ms  __sfvwrite()
           /* TID 0xb113 */
 16343 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 16343 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xb113 */
 16343 ms  mach_msg_overwrite()
 16343 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 16343 ms  __sfvwrite()
 16343 ms  __sfvwrite()
 16343 ms  av_readwrite_dispatch_queue_read()
 16343 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xee13 */
 16344 ms  __sfvwrite()
           /* TID 0xf41b */
 16344 ms  __sfvwrite()
           /* TID 0xee13 */
 16344 ms  __sfvwrite()
           /* TID 0xf41b */
 16344 ms  __sfvwrite()
           /* TID 0xee13 */
 16344 ms  __sfvwrite()
           /* TID 0xf41b */
 16344 ms  __sfvwrite()
 16344 ms  __sfvwrite()
           /* TID 0xee13 */
 16344 ms  av_readwrite_dispatch_queue_read()
 16344 ms  __sfvwrite()
 16344 ms  __sfvwrite()
 16344 ms  __sfvwrite()
 16344 ms  __sfvwrite()
 16344 ms  __sfvwrite()
 16344 ms  __sfvwrite()
 16344 ms  __sfvwrite()
 16344 ms  __sfvwrite()
 16344 ms  __sfvwrite()
           /* TID 0xf41b */
 16344 ms  __sfvwrite()
 16344 ms  __sfvwrite()
           /* TID 0xee13 */
 16345 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xb113 */
 16345 ms  mach_msg_overwrite()
 16345 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 16345 ms  __sfvwrite()
 16345 ms  __sfvwrite()
 16345 ms  __sfvwrite()
 16345 ms  __sfvwrite()
 16345 ms  __sfvwrite()
 16345 ms  __sfvwrite()
 16345 ms  __sfvwrite()
 16345 ms  __sfvwrite()
           /* TID 0xf41b */
 16345 ms  __sfvwrite()
 16345 ms  __sfvwrite()
           /* TID 0xee13 */
 16345 ms  __sfvwrite()
 16345 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 16345 ms  __sfvwrite()
 16345 ms  __sfvwrite()
           /* TID 0x103 */
 16368 ms  mach_msg_overwrite()
 16368 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 16368 ms  __sfvwrite()
 16368 ms  __sfvwrite()
 16368 ms  __sfvwrite()
 16368 ms  __sfvwrite()
 16368 ms  __sfvwrite()
 16368 ms  __sfvwrite()
 16368 ms  __sfvwrite()
 16368 ms  __sfvwrite()
 16368 ms  __sfvwrite()
           /* TID 0x103 */
 16381 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 16525 ms  mach_msg_overwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16526 ms  __sfvwrite()
 16527 ms  __sfvwrite()
 16527 ms  __sfvwrite()
 16527 ms  __sfvwrite()
 16527 ms  __sfvwrite()
 16527 ms  __sfvwrite()
 16527 ms  __sfvwrite()
 16527 ms  __sfvwrite()
 16527 ms  __sfvwrite()
 16527 ms  __sfvwrite()
 16527 ms  __sfvwrite()
 16527 ms  __sfvwrite()
 16527 ms  av_readwrite_dispatch_queue_read()
 16527 ms  __sfvwrite()
 16527 ms  __sfvwrite()
 16527 ms  __sfvwrite()
 16527 ms  __sfvwrite()
 16527 ms  __sfvwrite()
 16527 ms  __sfvwrite()
 16527 ms  __sfvwrite()
 16527 ms  __sfvwrite()
 16527 ms  av_readwrite_dispatch_queue_read()
 16527 ms     | av_readwrite_dispatch_queue_read()
 16527 ms     |    | av_readwrite_dispatch_queue_read()
 16528 ms     | __sfvwrite()
 16528 ms     | __sfvwrite()
 16528 ms     | __sfvwrite()
 16528 ms     | __sfvwrite()
 16528 ms  av_readwrite_dispatch_queue_read()
 16528 ms  av_readwrite_dispatch_queue_read()
 16532 ms  av_readwrite_dispatch_queue_read()
 16532 ms  mach_msg_overwrite()
 16532 ms  mach_msg_overwrite()
 16533 ms  av_readwrite_dispatch_queue_read()
 16533 ms  av_readwrite_dispatch_queue_read()
 16533 ms  av_readwrite_dispatch_queue_read()
 16533 ms  av_readwrite_dispatch_queue_read()
 16533 ms  __sfvwrite()
 16533 ms  _ZNK13CoreAnalytics6Client15sendEventAlwaysENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS1_8functionIFN10applesauce3xpc6objectEvEEE18XPCMessagePriority18EventPayloadFormat()
 16534 ms     | _ZNK13CoreAnalytics6Client14sendXpcMessageEN10applesauce3xpc4dictE18XPCMessagePriorityb()
 16534 ms     |    | av_readwrite_dispatch_queue_read()
 16534 ms     |    |    | _ZNK13CoreAnalytics6Client19sendXpcMessage_syncEN10applesauce3xpc4dictE18XPCMessagePriorityb()
 16534 ms  mach_msg_overwrite()
 16534 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 16534 ms  av_readwrite_dispatch_queue_read()
 16534 ms  xpc_connection_send_message_with_reply()
           /* TID 0xf41b */
 16534 ms  xpc_connection_send_message()
 16534 ms     | dispatch_mach_send_with_result()
 16534 ms  xpc_connection_send_message()
 16534 ms     | dispatch_mach_send_with_result()
 16534 ms  xpc_connection_send_message()
 16534 ms     | dispatch_mach_send_with_result()
 16534 ms  xpc_connection_send_message()
 16534 ms     | dispatch_mach_send_with_result()
           /* TID 0xee13 */
 16534 ms     | dispatch_mach_send_with_result_and_async_reply_4libxpc()
           /* TID 0xf41b */
 16534 ms  av_readwrite_dispatch_queue_read()
 16534 ms  av_readwrite_dispatch_queue_read()
 16535 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xee13 */
 16535 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 16535 ms  av_readwrite_dispatch_queue_read()
 16535 ms  xpc_connection_send_message()
 16535 ms     | dispatch_mach_send_with_result()
 16535 ms  xpc_connection_send_message()
 16535 ms     | dispatch_mach_send_with_result()
 16535 ms  xpc_connection_send_message()
 16535 ms     | dispatch_mach_send_with_result()
 16535 ms  xpc_connection_send_message()
 16535 ms     | dispatch_mach_send_with_result()
 16535 ms  __sfvwrite()
 16535 ms  __sfvwrite()
 16536 ms  __sfvwrite()
 16536 ms  __sfvwrite()
 16536 ms  __sfvwrite()
 16536 ms  __sfvwrite()
 16536 ms  __sfvwrite()
 16536 ms  __sfvwrite()
 16537 ms  av_readwrite_dispatch_queue_read()
 16537 ms  mach_msg_overwrite()
 16537 ms  mach_msg_overwrite()
 16538 ms  av_readwrite_dispatch_queue_read()
 16538 ms  av_readwrite_dispatch_queue_read()
 16538 ms  av_readwrite_dispatch_queue_read()
 16538 ms  xpc_connection_send_message()
 16538 ms     | dispatch_mach_send_with_result()
 16538 ms  xpc_connection_send_message()
 16538 ms     | dispatch_mach_send_with_result()
 16538 ms  xpc_connection_send_message()
 16538 ms     | dispatch_mach_send_with_result()
 16538 ms  xpc_connection_send_message()
 16538 ms     | dispatch_mach_send_with_result()
 16539 ms  __sfvwrite()
 16539 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 16539 ms  __sfvwrite()
 16539 ms  __sfvwrite()
 16539 ms  __sfvwrite()
 16539 ms  __sfvwrite()
 16539 ms  __sfvwrite()
 16539 ms  __sfvwrite()
 16539 ms  __sfvwrite()
 16539 ms  __sfvwrite()
 16539 ms  __sfvwrite()
 16539 ms  __sfvwrite()
 16539 ms  av_readwrite_dispatch_queue_read()
 16543 ms  mach_msg_overwrite()
 16543 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 16543 ms  __sfvwrite()
 16543 ms  __sfvwrite()
 16543 ms  __sfvwrite()
 16543 ms  __sfvwrite()
 16543 ms  __sfvwrite()
 16543 ms  __sfvwrite()
 16543 ms  __sfvwrite()
 16543 ms  __sfvwrite()
 16543 ms  __sfvwrite()
 16543 ms  __sfvwrite()
 16543 ms  __sfvwrite()
 16543 ms  __sfvwrite()
 16543 ms  __sfvwrite()
 16543 ms  __sfvwrite()
 16543 ms  __sfvwrite()
 16543 ms  __sfvwrite()
 16543 ms  __sfvwrite()
 16543 ms  __sfvwrite()
 16543 ms  av_readwrite_dispatch_queue_read()
 16551 ms  mach_msg_overwrite()
 16551 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 16551 ms  __sfvwrite()
 16551 ms  __sfvwrite()
 16551 ms  __sfvwrite()
 16551 ms  __sfvwrite()
 16551 ms  __sfvwrite()
 16551 ms  __sfvwrite()
 16551 ms  __sfvwrite()
 16551 ms  __sfvwrite()
 16551 ms  __sfvwrite()
 16551 ms  av_readwrite_dispatch_queue_read()
 16551 ms  av_readwrite_dispatch_queue_read()
 16551 ms     | mach_msg_overwrite()
 16551 ms     | __sfvwrite()
 16551 ms     | mach_msg_overwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16552 ms     | __sfvwrite()
 16553 ms     | __sfvwrite()
 16553 ms     | __sfvwrite()
 16553 ms     | __sfvwrite()
 16553 ms     | __sfvwrite()
 16553 ms     | __sfvwrite()
 16553 ms     | __sfvwrite()
 16553 ms     | __sfvwrite()
 16553 ms     | __sfvwrite()
 16553 ms     | __sfvwrite()
 16553 ms     | __sfvwrite()
 16553 ms     | __sfvwrite()
 16553 ms     | __sfvwrite()
 16553 ms     | __sfvwrite()
 16553 ms     | __sfvwrite()
 16553 ms     | __sfvwrite()
 16553 ms     | __sfvwrite()
 16553 ms     | av_readwrite_dispatch_queue_read()
 16553 ms  __sfvwrite()
 16553 ms  __sfvwrite()
 16553 ms  __sfvwrite()
 16553 ms  __sfvwrite()
 16553 ms  __sfvwrite()
 16553 ms  __sfvwrite()
 16553 ms  __sfvwrite()
 16553 ms  __sfvwrite()
 16553 ms  __sfvwrite()
 16553 ms  av_readwrite_dispatch_queue_read()
 16574 ms  mach_msg_overwrite()
 16574 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 16575 ms  __sfvwrite()
 16575 ms  __sfvwrite()
 16575 ms  __sfvwrite()
 16575 ms  __sfvwrite()
 16575 ms  __sfvwrite()
 16575 ms  __sfvwrite()
 16575 ms  __sfvwrite()
 16575 ms  __sfvwrite()
 16575 ms  __sfvwrite()
 16686 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 16687 ms  __sfvwrite()
 16687 ms  __sfvwrite()
 16687 ms  __sfvwrite()
 16687 ms  __sfvwrite()
           /* TID 0xf41b */
 16687 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 16687 ms  __sfvwrite()
 16687 ms  __sfvwrite()
 16687 ms  __sfvwrite()
 16688 ms  __sfvwrite()
 16688 ms  __sfvwrite()
 16688 ms  __sfvwrite()
 16688 ms  __sfvwrite()
 16688 ms  __sfvwrite()
 16688 ms  __sfvwrite()
 16688 ms  __sfvwrite()
 16688 ms  __sfvwrite()
 16689 ms  __sfvwrite()
 16689 ms  mach_msg_overwrite()
 16689 ms  mach_msg_overwrite()
 16689 ms  __sfvwrite()
 16689 ms  __sfvwrite()
 16689 ms  __sfvwrite()
 16689 ms  __sfvwrite()
 16689 ms  __sfvwrite()
 16689 ms  __sfvwrite()
 16690 ms  __sfvwrite()
 16690 ms  mach_msg_overwrite()
 16690 ms  __sfvwrite()
 16690 ms  mach_msg_overwrite()
 16690 ms  __sfvwrite()
 16690 ms  __sfvwrite()
 16690 ms  SecPolicyCreateiAP()
 16691 ms  av_readwrite_dispatch_queue_read()
 16691 ms  av_readwrite_dispatch_queue_read()
 16691 ms  av_readwrite_dispatch_queue_read()
 16691 ms  av_readwrite_dispatch_queue_read()
 16692 ms  av_readwrite_dispatch_queue_read()
 16692 ms     | securityd_send_sync_and_do()
 16692 ms     |    | mach_msg_overwrite()
 16692 ms     |    | mach_msg_overwrite()
 16692 ms     |    | mach_msg_overwrite()
 16693 ms     |    | _xpc_dictionary_extract_mach_send()
 16693 ms     |    | xpc_connection_send_message_with_reply_sync()
 16693 ms     |    |    | dispatch_mach_send_with_result_and_wait_for_reply()
 16693 ms     |    |    |    | mach_msg_overwrite()
 16697 ms     |    | __sfvwrite()
 16697 ms     |    | av_readwrite_dispatch_queue_read()
 16697 ms     |    | av_readwrite_dispatch_queue_read()
 16697 ms     |    | __sfvwrite()
 16698 ms  av_readwrite_dispatch_queue_read()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16698 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  __sfvwrite()
 16699 ms  av_readwrite_dispatch_queue_read()
 16700 ms  __sfvwrite()
 16700 ms  __sfvwrite()
 16700 ms  __sfvwrite()
 16700 ms  __sfvwrite()
 16700 ms  __sfvwrite()
 16700 ms  __sfvwrite()
 16700 ms  __sfvwrite()
 16700 ms  __sfvwrite()
 16700 ms  __sfvwrite()
 16700 ms  av_readwrite_dispatch_queue_read()
 16717 ms  mach_msg_overwrite()
 16717 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 16717 ms  __sfvwrite()
 16717 ms  __sfvwrite()
 16717 ms  __sfvwrite()
 16717 ms  __sfvwrite()
 16717 ms  __sfvwrite()
 16718 ms  __sfvwrite()
 16718 ms  __sfvwrite()
 16718 ms  __sfvwrite()
 16718 ms  __sfvwrite()
           /* TID 0xee13 */
 16723 ms  mach_msg_overwrite()
 16723 ms  mach_msg_overwrite()
 16723 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 17195 ms  mach_msg_overwrite()
 17195 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 17195 ms  __sfvwrite()
 17195 ms  __sfvwrite()
 17195 ms  __sfvwrite()
 17195 ms  __sfvwrite()
 17195 ms  __sfvwrite()
 17196 ms  __sfvwrite()
 17196 ms  __sfvwrite()
 17196 ms  __sfvwrite()
 17196 ms  __sfvwrite()
 17196 ms  __sfvwrite()
 17196 ms  __sfvwrite()
 17196 ms  __sfvwrite()
 17196 ms  __sfvwrite()
 17196 ms  __sfvwrite()
 17197 ms  __sfvwrite()
 17197 ms  __sfvwrite()
 17197 ms  __sfvwrite()
 17197 ms  SecPolicyCreateiAP()
 17197 ms  av_readwrite_dispatch_queue_read()
 17197 ms  av_readwrite_dispatch_queue_read()
 17198 ms  av_readwrite_dispatch_queue_read()
 17198 ms  av_readwrite_dispatch_queue_read()
 17198 ms  av_readwrite_dispatch_queue_read()
 17198 ms     | securityd_send_sync_and_do()
 17198 ms     |    | mach_msg_overwrite()
 17198 ms     |    | mach_msg_overwrite()
 17198 ms     |    | mach_msg_overwrite()
 17199 ms     |    | _xpc_dictionary_extract_mach_send()
 17199 ms     |    | xpc_connection_send_message_with_reply_sync()
 17199 ms     |    |    | dispatch_mach_send_with_result_and_wait_for_reply()
 17199 ms     |    |    |    | mach_msg_overwrite()
 17206 ms     |    | __sfvwrite()
 17206 ms     |    | av_readwrite_dispatch_queue_read()
 17206 ms     |    | av_readwrite_dispatch_queue_read()
 17206 ms     |    | __sfvwrite()
 17206 ms  av_readwrite_dispatch_queue_read()
 17206 ms  av_readwrite_dispatch_queue_read()
 17206 ms  ccn_write_int_size()
 17206 ms  ccn_write_int_size()
 17206 ms  ccn_write_int_size()
 17206 ms  ccn_write_int()
 17206 ms     | ccn_write_uint()
 17206 ms     |    | ccn_write_uint_size()
 17206 ms  ccn_write_int_size()
 17206 ms  ccn_write_int()
 17207 ms     | ccn_write_uint()
 17207 ms     |    | ccn_write_uint_size()
 17208 ms  ccn_write_uint_padded_ct()
 17208 ms     | ccn_write_uint_size()
 17208 ms  ccn_write_uint_padded_ct()
 17208 ms     | ccn_write_uint_size()
 17208 ms  SecCertificateCopyiAPAuthCapabilities()
 17208 ms  __sfvwrite()
 17208 ms  mach_msg_overwrite()
 17208 ms  mach_msg_overwrite()
 17209 ms  __sfvwrite()
 17209 ms  __sfvwrite()
 17209 ms  __sfvwrite()
 17209 ms  __sfvwrite()
 17209 ms  __sfvwrite()
 17209 ms  __sfvwrite()
 17209 ms  __sfvwrite()
 17209 ms  __sfvwrite()
 17209 ms  __sfvwrite()
 17209 ms  __sfvwrite()
 17209 ms  __sfvwrite()
 17209 ms  __sfvwrite()
 17209 ms  __sfvwrite()
 17209 ms  __sfvwrite()
 17209 ms  __sfvwrite()
 17209 ms  __sfvwrite()
 17209 ms  __sfvwrite()
 17210 ms  __sfvwrite()
 17210 ms  __sfvwrite()
 17210 ms  __sfvwrite()
 17210 ms  __sfvwrite()
 17210 ms  __sfvwrite()
 17210 ms  __sfvwrite()
 17210 ms  SecCertificateCopyiAPAuthCapabilities()
 17210 ms  __sfvwrite()
 17210 ms  __sfvwrite()
 17210 ms  av_readwrite_dispatch_queue_read()
 17210 ms  av_readwrite_dispatch_queue_read()
 17211 ms  av_readwrite_dispatch_queue_read()
 17211 ms  SecCertificateCopyiAPAuthCapabilities()
           /* TID 0xf41b */
 17212 ms  mach_msg_overwrite()
 17212 ms  mach_msg_overwrite()
 17213 ms  mach_msg_overwrite()
 17216 ms  mach_msg_overwrite()
 17216 ms  mach_msg_overwrite()
 17221 ms  mach_msg_overwrite()
 17221 ms  mach_msg_overwrite()
 17222 ms  mach_msg_overwrite()
 17222 ms  mach_msg_overwrite()
 17226 ms  mach_msg_overwrite()
 17226 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 17226 ms  av_readwrite_dispatch_queue_read()
 17227 ms  av_readwrite_dispatch_queue_read()
 17227 ms  av_readwrite_dispatch_queue_read()
 17227 ms  av_readwrite_dispatch_queue_read()
 17227 ms  xpc_connection_send_message()
 17227 ms     | dispatch_mach_send_with_result()
 17227 ms  xpc_connection_send_message()
 17227 ms     | dispatch_mach_send_with_result()
 17227 ms  xpc_connection_send_message()
 17228 ms     | dispatch_mach_send_with_result()
 17228 ms  xpc_connection_send_message()
 17228 ms     | dispatch_mach_send_with_result()
 17228 ms  xpc_connection_send_message()
 17228 ms     | dispatch_mach_send_with_result()
 17228 ms  xpc_connection_send_message()
 17228 ms     | dispatch_mach_send_with_result()
 17228 ms  xpc_connection_send_message()
 17228 ms     | dispatch_mach_send_with_result()
 17228 ms  xpc_connection_send_message()
 17228 ms     | dispatch_mach_send_with_result()
 17229 ms  __sfvwrite()
 17229 ms  __sfvwrite()
 17229 ms  __sfvwrite()
 17229 ms  __sfvwrite()
 17229 ms  __sfvwrite()
 17229 ms  __sfvwrite()
 17229 ms  __sfvwrite()
 17229 ms  __sfvwrite()
 17229 ms  __sfvwrite()
 17229 ms  av_readwrite_dispatch_queue_read()
 17229 ms  __sfvwrite()
 17229 ms  __sfvwrite()
 17229 ms  __sfvwrite()
 17229 ms  __sfvwrite()
 17229 ms  __sfvwrite()
 17229 ms  __sfvwrite()
 17230 ms  __sfvwrite()
 17230 ms  __sfvwrite()
 17230 ms  __sfvwrite()
 17230 ms  av_readwrite_dispatch_queue_read()
 17237 ms  mach_msg_overwrite()
 17237 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 17237 ms  __sfvwrite()
 17237 ms  __sfvwrite()
 17237 ms  __sfvwrite()
 17237 ms  __sfvwrite()
 17237 ms  __sfvwrite()
 17237 ms  __sfvwrite()
 17237 ms  __sfvwrite()
 17237 ms  __sfvwrite()
 17237 ms  __sfvwrite()
 17237 ms  __sfvwrite()
 17237 ms  __sfvwrite()
 17237 ms  __sfvwrite()
 17237 ms  __sfvwrite()
 17237 ms  __sfvwrite()
 17237 ms  __sfvwrite()
 17237 ms  __sfvwrite()
 17237 ms  __sfvwrite()
 17238 ms  __sfvwrite()
 17238 ms  av_readwrite_dispatch_queue_read()
 17244 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 17244 ms  __sfvwrite()
 17244 ms  __sfvwrite()
 17244 ms  __sfvwrite()
           /* TID 0xf41b */
 17244 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 17244 ms  __sfvwrite()
 17244 ms  __sfvwrite()
 17244 ms  __sfvwrite()
 17244 ms  __sfvwrite()
 17244 ms  __sfvwrite()
 17244 ms  __sfvwrite()
           /* TID 0xf41b */
 17244 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 17244 ms  __sfvwrite()
 17244 ms  __sfvwrite()
 17244 ms  __sfvwrite()
 17244 ms  __sfvwrite()
 17244 ms  __sfvwrite()
 17244 ms  __sfvwrite()
 17244 ms  __sfvwrite()
 17244 ms  __sfvwrite()
 17244 ms  __sfvwrite()
 17245 ms  mach_msg_overwrite()
 17245 ms  mach_msg_overwrite()
 17245 ms  __sfvwrite()
 17245 ms  __sfvwrite()
 17245 ms  __sfvwrite()
 17245 ms  __sfvwrite()
           /* TID 0xf41b */
 17245 ms  av_readwrite_dispatch_queue_read()
 17245 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xee13 */
 17245 ms  __sfvwrite()
 17245 ms  __sfvwrite()
 17245 ms  __sfvwrite()
 17245 ms  __sfvwrite()
 17245 ms  __sfvwrite()
 17245 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 17245 ms  av_readwrite_dispatch_queue_read()
 17245 ms  mach_msg_overwrite()
 17246 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 17246 ms  __sfvwrite()
 17246 ms  __sfvwrite()
 17246 ms  __sfvwrite()
 17246 ms  __sfvwrite()
 17246 ms  __sfvwrite()
 17246 ms  __sfvwrite()
 17246 ms  __sfvwrite()
 17246 ms  __sfvwrite()
 17246 ms  __sfvwrite()
 17246 ms  __sfvwrite()
 17246 ms  __sfvwrite()
 17246 ms  __sfvwrite()
 17246 ms  __sfvwrite()
 17246 ms  __sfvwrite()
 17246 ms  __sfvwrite()
 17246 ms  __sfvwrite()
 17246 ms  __sfvwrite()
 17246 ms  __sfvwrite()
 17246 ms  __sfvwrite()
 17248 ms  writev(fd=0x2, iov=0x16e23a4c8, iovcnt=0x3)
 17248 ms  xpc_connection_send_message()
 17248 ms     | dispatch_mach_send_with_result()
 17248 ms  xpc_connection_send_message()
 17248 ms     | dispatch_mach_send_with_result()
 17248 ms  xpc_connection_send_message()
 17248 ms     | dispatch_mach_send_with_result()
 17249 ms  xpc_connection_send_message()
 17249 ms     | dispatch_mach_send_with_result()
 17249 ms  av_readwrite_dispatch_queue_read()
 17249 ms  av_readwrite_dispatch_queue_read()
 17249 ms  av_readwrite_dispatch_queue_read()
 17249 ms  av_readwrite_dispatch_queue_read()
 17249 ms  __sfvwrite()
 17250 ms  av_readwrite_dispatch_queue_read()
 17252 ms  __sfvwrite()
 17252 ms  __sfvwrite()
 17252 ms  __sfvwrite()
 17252 ms  __sfvwrite()
 17252 ms  __sfvwrite()
 17253 ms  __sfvwrite()
 17253 ms  __sfvwrite()
 17253 ms  __sfvwrite()
 17253 ms  av_readwrite_dispatch_queue_read()
 17253 ms     | mach_msg_overwrite()
 17253 ms     | av_readwrite_dispatch_queue_read()
 17253 ms     | __sfvwrite()
 17253 ms     | __sfvwrite()
 17253 ms     | __sfvwrite()
 17253 ms     | __sfvwrite()
           /* TID 0x103 */
 17253 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 17253 ms     | mach_msg_overwrite()
 17253 ms     | mach_msg_overwrite()
 17253 ms  av_readwrite_dispatch_queue_read()
 17253 ms  av_readwrite_dispatch_queue_read()
 17253 ms  av_readwrite_dispatch_queue_read()
 17253 ms  av_readwrite_dispatch_queue_read()
 17253 ms  av_readwrite_dispatch_queue_read()
 17254 ms  __sfvwrite()
 17254 ms  mach_msg_overwrite()
 17254 ms  mach_msg_overwrite()
 17254 ms  av_readwrite_dispatch_queue_read()
 17254 ms  av_readwrite_dispatch_queue_read()
 17254 ms  av_readwrite_dispatch_queue_read()
 17254 ms  av_readwrite_dispatch_queue_read()
 17254 ms  xpc_connection_send_message()
 17254 ms     | dispatch_mach_send_with_result()
 17254 ms  xpc_connection_send_message()
 17254 ms     | dispatch_mach_send_with_result()
 17255 ms  xpc_connection_send_message()
 17255 ms     | dispatch_mach_send_with_result()
 17255 ms  xpc_connection_send_message()
 17255 ms     | dispatch_mach_send_with_result()
 17255 ms  __sfvwrite()
 17255 ms  __sfvwrite()
 17255 ms  __sfvwrite()
 17255 ms  __sfvwrite()
 17255 ms  xpc_connection_send_message()
 17255 ms     | dispatch_mach_send_with_result()
 17255 ms  xpc_connection_send_message()
 17255 ms     | dispatch_mach_send_with_result()
 17255 ms  xpc_connection_send_message()
 17255 ms     | dispatch_mach_send_with_result()
 17255 ms  xpc_connection_send_message()
 17255 ms     | dispatch_mach_send_with_result()
 17255 ms  av_readwrite_dispatch_queue_read()
 17255 ms  av_readwrite_dispatch_queue_read()
 17256 ms  av_readwrite_dispatch_queue_read()
 17256 ms  av_readwrite_dispatch_queue_read()
 17256 ms  av_readwrite_dispatch_queue_read()
 17256 ms  av_readwrite_dispatch_queue_read()
 17257 ms  __sfvwrite()
 17257 ms  __sfvwrite()
 17257 ms  av_readwrite_dispatch_queue_read()
 17257 ms  av_readwrite_dispatch_queue_read()
 17257 ms  av_readwrite_dispatch_queue_read()
           /* TID 0x103 */
 17263 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 17263 ms  mach_msg_overwrite()
 17263 ms  mach_msg_overwrite()
 17264 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 17264 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 17264 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 17264 ms  av_readwrite_dispatch_queue_read()
 17264 ms  av_readwrite_dispatch_queue_read()
 17264 ms  av_readwrite_dispatch_queue_read()
 17265 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 17265 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 17265 ms  av_readwrite_dispatch_queue_read()
 17265 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 17265 ms  mach_msg_overwrite()
 17265 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 17265 ms  __sfvwrite()
 17265 ms  __sfvwrite()
 17265 ms  av_readwrite_dispatch_queue_read()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  __sfvwrite()
 17266 ms  writev(fd=0x2, iov=0x16e23a2b8, iovcnt=0x3)
 17267 ms  xpc_connection_send_message()
 17267 ms     | dispatch_mach_send_with_result()
           /* TID 0xf41b */
 17267 ms  __sfvwrite()
 17267 ms  __sfvwrite()
 17267 ms  __sfvwrite()
 17267 ms  __sfvwrite()
           /* TID 0xee13 */
 17267 ms  av_readwrite_dispatch_queue_read()
 17267 ms  xpc_connection_send_message_with_reply_sync()
 17267 ms     | dispatch_mach_send_with_result_and_wait_for_reply()
 17267 ms     |    | mach_msg_overwrite()
           /* TID 0xa81f */
 17267 ms  xpc_connection_send_message()
 17267 ms     | dispatch_mach_send_with_result()
           /* TID 0xf41b */
 17267 ms  __sfvwrite()
 17267 ms  __sfvwrite()
 17268 ms  av_readwrite_dispatch_queue_read()
 17268 ms  av_readwrite_dispatch_queue_read()
 17268 ms  __sfvwrite()
 17268 ms  __sfvwrite()
 17268 ms  __sfvwrite()
 17268 ms  __sfvwrite()
           /* TID 0xee13 */
 17268 ms  av_readwrite_dispatch_queue_read()
 17268 ms  xpc_connection_send_message_with_reply_sync()
           /* TID 0xf41b */
 17269 ms  __sfvwrite()
           /* TID 0xee13 */
 17269 ms     | dispatch_mach_send_with_result_and_wait_for_reply()
           /* TID 0xf41b */
 17269 ms  __sfvwrite()
           /* TID 0xee13 */
 17269 ms     |    | mach_msg_overwrite()
 17269 ms  av_readwrite_dispatch_queue_read()
 17269 ms  xpc_connection_send_message_with_reply_sync()
 17269 ms     | dispatch_mach_send_with_result_and_wait_for_reply()
 17269 ms     |    | mach_msg_overwrite()
           /* TID 0xa81f */
 17269 ms  __sfvwrite()
 17270 ms  __sfvwrite()
 17270 ms  __sfvwrite()
 17270 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 17270 ms  av_readwrite_dispatch_queue_read()
 17270 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xa81f */
 17270 ms  __sfvwrite()
 17270 ms  __sfvwrite()
 17270 ms  __sfvwrite()
 17270 ms  __sfvwrite()
 17270 ms  __sfvwrite()
           /* TID 0xee13 */
 17270 ms  __sfvwrite()
           /* TID 0xf41b */
 17270 ms  __sfvwrite()
 17270 ms  __sfvwrite()
           /* TID 0xee13 */
 17270 ms  __sfvwrite()
           /* TID 0xf41b */
 17270 ms  __sfvwrite()
           /* TID 0xee13 */
 17270 ms  av_readwrite_dispatch_queue_read()
 17270 ms  xpc_connection_send_message_with_reply_sync()
 17271 ms     | dispatch_mach_send_with_result_and_wait_for_reply()
           /* TID 0xf41b */
 17271 ms  __sfvwrite()
           /* TID 0xee13 */
 17271 ms     |    | mach_msg_overwrite()
           /* TID 0xa81f */
 17271 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 17271 ms  __sfvwrite()
 17271 ms  __sfvwrite()
           /* TID 0xee13 */
 17271 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 17272 ms  av_readwrite_dispatch_queue_read()
 17272 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xee13 */
 17272 ms  xpc_connection_send_message()
 17272 ms     | dispatch_mach_send_with_result()
           /* TID 0x103 */
 17272 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 17272 ms  __sfvwrite()
 17272 ms  __sfvwrite()
           /* TID 0xee13 */
 17272 ms  xpc_connection_send_message()
           /* TID 0xa81f */
 17272 ms  mach_msg_overwrite()
           /* TID 0xee13 */
 17272 ms     | dispatch_mach_send_with_result()
           /* TID 0xf41b */
 17272 ms  __sfvwrite()
 17273 ms  __sfvwrite()
           /* TID 0xee13 */
 17273 ms  xpc_connection_send_message()
 17273 ms     | dispatch_mach_send_with_result()
           /* TID 0xb113 */
 17273 ms  xpc_connection_send_message()
 17273 ms     | dispatch_mach_send_with_result()
           /* TID 0xa81f */
 17273 ms  mach_msg_overwrite()
 17273 ms  mach_msg_overwrite()
 17273 ms  __sfvwrite()
 17273 ms  mach_msg_overwrite()
 17273 ms  __sfvwrite()
 17273 ms  __sfvwrite()
           /* TID 0xee13 */
 17273 ms  xpc_connection_send_message()
 17273 ms     | dispatch_mach_send_with_result()
           /* TID 0xf41b */
 17273 ms  __sfvwrite()
 17273 ms  __sfvwrite()
           /* TID 0xa81f */
 17273 ms  __sfvwrite()
 17273 ms  __sfvwrite()
 17273 ms  __sfvwrite()
 17273 ms  __sfvwrite()
 17273 ms  __sfvwrite()
 17274 ms  __sfvwrite()
 17274 ms  mach_msg_overwrite()
 17274 ms  __sfvwrite()
           /* TID 0xf41b */
 17274 ms  av_readwrite_dispatch_queue_read()
 17274 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xa81f */
 17274 ms  xpc_connection_send_message()
           /* TID 0xee13 */
 17274 ms  xpc_connection_send_message()
           /* TID 0xf41b */
 17274 ms  __sfvwrite()
 17274 ms  __sfvwrite()
 17274 ms  __sfvwrite()
           /* TID 0xee13 */
 17274 ms     | dispatch_mach_send_with_result()
           /* TID 0xef43 */
 17274 ms  xpc_connection_send_message()
 17274 ms     | dispatch_mach_send_with_result()
           /* TID 0xb113 */
 17274 ms  xpc_connection_send_message()
 17274 ms     | dispatch_mach_send_with_result()
           /* TID 0xee13 */
 17274 ms  xpc_connection_send_message()
           /* TID 0xf41b */
 17274 ms  __sfvwrite()
           /* TID 0xac4b */
 17274 ms  xpc_connection_send_message()
 17274 ms     | dispatch_mach_send_with_result()
           /* TID 0xef43 */
 17274 ms  xpc_connection_send_message()
 17275 ms     | dispatch_mach_send_with_result()
           /* TID 0xa81f */
 17275 ms     | dispatch_mach_send_with_result()
           /* TID 0xf41b */
 17275 ms  __sfvwrite()
 17275 ms  __sfvwrite()
           /* TID 0xa81f */
 17275 ms  xpc_connection_send_message()
 17275 ms     | dispatch_mach_send_with_result()
 17275 ms  xpc_connection_send_message()
           /* TID 0xee13 */
 17275 ms     | dispatch_mach_send_with_result()
           /* TID 0xa81f */
 17275 ms     | dispatch_mach_send_with_result()
 17275 ms  xpc_connection_send_message()
 17275 ms     | dispatch_mach_send_with_result()
 17275 ms  av_readwrite_dispatch_queue_read()
 17275 ms     | av_readwrite_dispatch_queue_read()
           /* TID 0xee13 */
 17276 ms  __sfvwrite()
 17276 ms  __sfvwrite()
 17276 ms  __sfvwrite()
 17276 ms  __sfvwrite()
 17276 ms  __sfvwrite()
 17276 ms  __sfvwrite()
 17276 ms  __sfvwrite()
 17276 ms  __sfvwrite()
 17276 ms  __sfvwrite()
 17276 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xac4b */
 17276 ms  xpc_connection_send_message()
           /* TID 0xf41b */
 17276 ms  av_readwrite_dispatch_queue_read()
 17276 ms  av_readwrite_dispatch_queue_read()
 17277 ms  __sfvwrite()
 17277 ms  __sfvwrite()
           /* TID 0xef43 */
 17277 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 17277 ms  __sfvwrite()
 17277 ms  __sfvwrite()
           /* TID 0xac4b */
 17277 ms     | dispatch_mach_send_with_result()
           /* TID 0xf41b */
 17277 ms  __sfvwrite()
 17277 ms  __sfvwrite()
 17278 ms  av_readwrite_dispatch_queue_read()
 17278 ms  av_readwrite_dispatch_queue_read()
 17278 ms  av_readwrite_dispatch_queue_read()
 17278 ms  av_readwrite_dispatch_queue_read()
 17278 ms  __sfvwrite()
 17278 ms  __sfvwrite()
 17278 ms  __sfvwrite()
 17278 ms  __sfvwrite()
 17278 ms  __sfvwrite()
 17278 ms  __sfvwrite()
 17279 ms  av_readwrite_dispatch_queue_read()
 17279 ms  av_readwrite_dispatch_queue_read()
 17279 ms  __sfvwrite()
 17279 ms  __sfvwrite()
 17279 ms  __sfvwrite()
 17279 ms  __sfvwrite()
 17280 ms  __sfvwrite()
 17280 ms  __sfvwrite()
 17280 ms  av_readwrite_dispatch_queue_read()
 17280 ms  av_readwrite_dispatch_queue_read()
 17280 ms  __sfvwrite()
 17280 ms  __sfvwrite()
 17280 ms  __sfvwrite()
 17280 ms  __sfvwrite()
           /* TID 0xef43 */
 17280 ms  xpc_connection_send_message()
           /* TID 0xf41b */
 17280 ms  __sfvwrite()
 17280 ms  __sfvwrite()
 17281 ms  av_readwrite_dispatch_queue_read()
 17281 ms  av_readwrite_dispatch_queue_read()
 17281 ms  __sfvwrite()
 17281 ms  __sfvwrite()
 17281 ms  __sfvwrite()
           /* TID 0xef43 */
 17281 ms     | dispatch_mach_send_with_result()
           /* TID 0xf41b */
 17281 ms  __sfvwrite()
           /* TID 0xac4b */
 17281 ms  __sfvwrite()
           /* TID 0xf123 */
 17281 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 17281 ms  av_readwrite_dispatch_queue_read()
 17281 ms     | av_readwrite_dispatch_queue_read()
           /* TID 0xf123 */
 17282 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 17282 ms     | xpc_connection_send_message_with_reply_sync()
           /* TID 0xf123 */
 17282 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 17282 ms     |    | dispatch_mach_send_with_result_and_wait_for_reply()
 17282 ms     |    |    | mach_msg_overwrite()
           /* TID 0xf123 */
 17282 ms  __sfvwrite()
 17282 ms  __sfvwrite()
 17282 ms  send(sockfd=0x9, buf=0x16e4f5c26, len=0x1, flags=0x0)
 17282 ms     | __sendto()
           /* TID 0xf41b */
 17282 ms  __sfvwrite()
 17283 ms  __sfvwrite()
           /* TID 0xf123 */
 17283 ms  mach_msg_overwrite()
 17283 ms  mach_msg_overwrite()
           /* TID 0xa81f */
 17283 ms  xpc_connection_send_message()
 17283 ms     | dispatch_mach_send_with_result()
 17283 ms  xpc_connection_send_message()
 17283 ms     | dispatch_mach_send_with_result()
           /* TID 0xf41b */
 17283 ms  av_readwrite_dispatch_queue_read()
 17284 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xa81f */
 17284 ms  xpc_connection_send_message()
 17284 ms     | dispatch_mach_send_with_result()
           /* TID 0xf41b */
 17284 ms  __sfvwrite()
 17284 ms  __sfvwrite()
 17284 ms  __sfvwrite()
 17284 ms  __sfvwrite()
           /* TID 0xa81f */
 17284 ms  xpc_connection_send_message()
 17284 ms     | dispatch_mach_send_with_result()
 17284 ms  xpc_connection_send_message()
 17284 ms     | dispatch_mach_send_with_result()
           /* TID 0xf41b */
 17284 ms  __sfvwrite()
 17284 ms  __sfvwrite()
 17284 ms  av_readwrite_dispatch_queue_read()
 17284 ms  av_readwrite_dispatch_queue_read()
 17284 ms  __sfvwrite()
 17284 ms  __sfvwrite()
 17284 ms  __sfvwrite()
 17285 ms  __sfvwrite()
           /* TID 0xe903 */
 17285 ms  send(sockfd=0x9, buf=0x16e606d58, len=0x1, flags=0x0)
 17285 ms     | __sendto()
 17285 ms  mach_msg_overwrite()
           /* TID 0xa81f */
 17285 ms  __sfvwrite()
           /* TID 0xf41b */
 17285 ms  __sfvwrite()
 17285 ms  __sfvwrite()
           /* TID 0xf123 */
 17285 ms  send(sockfd=0x9, buf=0x16e4f5b37, len=0x1, flags=0x0)
 17285 ms     | __sendto()
 17285 ms  send(sockfd=0x9, buf=0x16e4f5b36, len=0x1, flags=0x0)
 17285 ms     | __sendto()
 17285 ms  send(sockfd=0x9, buf=0x16e4f59c7, len=0x1, flags=0x0)
           /* TID 0xf41b */
 17285 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf123 */
 17285 ms     | __sendto()
           /* TID 0xa81f */
 17285 ms  __sfvwrite()
           /* TID 0xf41b */
 17285 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xa81f */
 17285 ms  av_readwrite_dispatch_queue_read()
 17286 ms     | mach_msg_overwrite()
           /* TID 0xf41b */
 17286 ms  __sfvwrite()
 17286 ms  __sfvwrite()
           /* TID 0xf123 */
 17286 ms  mach_msg_overwrite()
           /* TID 0xa81f */
 17286 ms  __sfvwrite()
 17286 ms  __sfvwrite()
           /* TID 0xe903 */
 17286 ms  mach_msg_overwrite()
           /* TID 0xa81f */
 17286 ms  av_readwrite_dispatch_queue_read()
 17286 ms     | mach_msg_overwrite()
           /* TID 0xf41b */
 17286 ms  __sfvwrite()
 17286 ms  __sfvwrite()
           /* TID 0xf123 */
 17287 ms  mach_msg_overwrite()
 17287 ms  mach_msg_overwrite()
 17287 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 17287 ms  av_readwrite_dispatch_queue_read()
 17287 ms     | av_readwrite_dispatch_queue_read()
 17287 ms     | xpc_connection_send_message_with_reply_sync()
 17287 ms     |    | dispatch_mach_send_with_result_and_wait_for_reply()
 17287 ms     |    |    | mach_msg_overwrite()
           /* TID 0xa81f */
 17288 ms  mach_msg_overwrite()
 17288 ms  mach_msg_overwrite()
           /* TID 0xac4b */
 17288 ms  __sfvwrite()
 17288 ms  __sfvwrite()
 17288 ms  __sfvwrite()
 17288 ms  __sfvwrite()
 17288 ms  __sfvwrite()
 17288 ms  __sfvwrite()
           /* TID 0xf41b */
 17288 ms  __sfvwrite()
 17288 ms  __sfvwrite()
           /* TID 0xac4b */
 17288 ms  __sfvwrite()
 17288 ms  __sfvwrite()
 17288 ms  __sfvwrite()
           /* TID 0xf41b */
 17289 ms  av_readwrite_dispatch_queue_read()
 17289 ms  av_readwrite_dispatch_queue_read()
 17289 ms  __sfvwrite()
 17289 ms  __sfvwrite()
 17289 ms  __sfvwrite()
 17289 ms  __sfvwrite()
 17290 ms  __sfvwrite()
 17290 ms  __sfvwrite()
 17290 ms  av_readwrite_dispatch_queue_read()
 17290 ms  av_readwrite_dispatch_queue_read()
 17291 ms  __sfvwrite()
 17291 ms  __sfvwrite()
 17291 ms  __sfvwrite()
 17291 ms  __sfvwrite()
 17291 ms  __sfvwrite()
 17291 ms  __sfvwrite()
           /* TID 0xac4b */
 17291 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 17291 ms  av_readwrite_dispatch_queue_read()
 17291 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xa81f */
 17291 ms  __sfvwrite()
           /* TID 0xf41b */
 17291 ms  __sfvwrite()
 17291 ms  __sfvwrite()
           /* TID 0xac4b */
 17291 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 17292 ms  __sfvwrite()
 17292 ms  __sfvwrite()
           /* TID 0xa81f */
 17292 ms  __sfvwrite()
 17292 ms  __sfvwrite()
 17292 ms  __sfvwrite()
 17292 ms  __sfvwrite()
 17292 ms  __sfvwrite()
 17292 ms  __sfvwrite()
 17292 ms  __sfvwrite()
 17292 ms  __sfvwrite()
 17292 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 17292 ms  __sfvwrite()
 17292 ms  __sfvwrite()
 17292 ms  av_readwrite_dispatch_queue_read()
 17292 ms  av_readwrite_dispatch_queue_read()
 17292 ms  __sfvwrite()
 17292 ms  __sfvwrite()
 17292 ms  __sfvwrite()
 17292 ms  __sfvwrite()
           /* TID 0xa81f */
 17293 ms  __sfvwrite()
           /* TID 0xac4b */
 17293 ms  mach_msg_overwrite()
           /* TID 0xa81f */
 17293 ms  __sfvwrite()
 17293 ms  __sfvwrite()
 17293 ms  __sfvwrite()
 17293 ms  __sfvwrite()
 17293 ms  __sfvwrite()
 17293 ms  __sfvwrite()
 17293 ms  __sfvwrite()
 17293 ms  __sfvwrite()
 17293 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 17293 ms  __sfvwrite()
 17293 ms  __sfvwrite()
 17293 ms  av_readwrite_dispatch_queue_read()
 17293 ms  av_readwrite_dispatch_queue_read()
 17293 ms  __sfvwrite()
 17294 ms  __sfvwrite()
 17294 ms  __sfvwrite()
 17294 ms  __sfvwrite()
 17294 ms  __sfvwrite()
 17294 ms  __sfvwrite()
 17294 ms  av_readwrite_dispatch_queue_read()
 17294 ms  av_readwrite_dispatch_queue_read()
 17295 ms  __sfvwrite()
 17295 ms  __sfvwrite()
 17295 ms  __sfvwrite()
 17295 ms  __sfvwrite()
 17295 ms  av_readwrite_dispatch_queue_read()
 17295 ms     | av_readwrite_dispatch_queue_read()
 17295 ms     | xpc_connection_send_message_with_reply_sync()
 17295 ms     |    | dispatch_mach_send_with_result_and_wait_for_reply()
 17295 ms     |    |    | mach_msg_overwrite()
 17296 ms  __sfvwrite()
 17296 ms  __sfvwrite()
 17296 ms  av_readwrite_dispatch_queue_read()
 17296 ms  av_readwrite_dispatch_queue_read()
 17296 ms  __sfvwrite()
 17296 ms  __sfvwrite()
 17296 ms  __sfvwrite()
 17296 ms  __sfvwrite()
 17297 ms  av_readwrite_dispatch_queue_read()
 17297 ms     | av_readwrite_dispatch_queue_read()
 17297 ms     | xpc_connection_send_message_with_reply_sync()
 17297 ms     |    | dispatch_mach_send_with_result_and_wait_for_reply()
 17297 ms     |    |    | mach_msg_overwrite()
           /* TID 0xa81f */
 17297 ms  mach_msg_overwrite()
           /* TID 0xac4b */
 17297 ms  __sfvwrite()
           /* TID 0xa81f */
 17297 ms  mach_msg_overwrite()
           /* TID 0xac4b */
 17297 ms  __sfvwrite()
 17297 ms  __sfvwrite()
 17297 ms  __sfvwrite()
 17297 ms  __sfvwrite()
 17297 ms  __sfvwrite()
 17297 ms  __sfvwrite()
 17298 ms  __sfvwrite()
 17298 ms  __sfvwrite()
           /* TID 0xa81f */
 17298 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 17298 ms  __sfvwrite()
 17298 ms  __sfvwrite()
           /* TID 0xb113 */
 17298 ms  mach_msg_overwrite()
 17298 ms  mach_msg_overwrite()
           /* TID 0xac4b */
 17298 ms  __sfvwrite()
 17298 ms  __sfvwrite()
 17298 ms  __sfvwrite()
 17298 ms  __sfvwrite()
 17298 ms  __sfvwrite()
 17298 ms  __sfvwrite()
 17298 ms  __sfvwrite()
 17298 ms  __sfvwrite()
 17298 ms  __sfvwrite()
           /* TID 0xf41b */
 17298 ms  av_readwrite_dispatch_queue_read()
 17298 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xac4b */
 17299 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 17299 ms  __sfvwrite()
 17299 ms  __sfvwrite()
 17299 ms  __sfvwrite()
 17299 ms  __sfvwrite()
           /* TID 0xb113 */
 17299 ms  mach_msg_overwrite()
 17299 ms  mach_msg_overwrite()
 17299 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 17303 ms  __sfvwrite()
 17304 ms  __sfvwrite()
           /* TID 0xac4b */
 17304 ms  __sfvwrite()
 17304 ms  __sfvwrite()
 17304 ms  __sfvwrite()
 17304 ms  __sfvwrite()
 17304 ms  __sfvwrite()
 17304 ms  __sfvwrite()
 17304 ms  __sfvwrite()
 17304 ms  __sfvwrite()
 17304 ms  __sfvwrite()
 17304 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xf41b */
 17304 ms  av_readwrite_dispatch_queue_read()
 17304 ms  av_readwrite_dispatch_queue_read()
 17304 ms  __sfvwrite()
 17304 ms  __sfvwrite()
 17304 ms  __sfvwrite()
 17304 ms  __sfvwrite()
 17305 ms  __sfvwrite()
 17305 ms  __sfvwrite()
 17305 ms  av_readwrite_dispatch_queue_read()
 17305 ms  av_readwrite_dispatch_queue_read()
 17305 ms  __sfvwrite()
 17305 ms  __sfvwrite()
 17305 ms  __sfvwrite()
 17305 ms  __sfvwrite()
 17306 ms  __sfvwrite()
 17306 ms  __sfvwrite()
 17306 ms  av_readwrite_dispatch_queue_read()
 17306 ms  av_readwrite_dispatch_queue_read()
 17306 ms  __sfvwrite()
 17306 ms  __sfvwrite()
 17306 ms  __sfvwrite()
 17306 ms  __sfvwrite()
 17307 ms  __sfvwrite()
 17307 ms  __sfvwrite()
 17307 ms  av_readwrite_dispatch_queue_read()
 17307 ms  av_readwrite_dispatch_queue_read()
 17307 ms  av_readwrite_dispatch_queue_read()
 17307 ms  av_readwrite_dispatch_queue_read()
 17307 ms  __sfvwrite()
 17307 ms  __sfvwrite()
 17307 ms  __sfvwrite()
 17307 ms  __sfvwrite()
 17308 ms  __sfvwrite()
 17308 ms  __sfvwrite()
           /* TID 0x103 */
 17309 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 17310 ms  av_readwrite_dispatch_queue_read()
 17310 ms  av_readwrite_dispatch_queue_read()
 17310 ms  __sfvwrite()
 17310 ms  __sfvwrite()
 17310 ms  __sfvwrite()
 17310 ms  __sfvwrite()
 17311 ms  __sfvwrite()
 17311 ms  __sfvwrite()
 17311 ms  av_readwrite_dispatch_queue_read()
 17311 ms  av_readwrite_dispatch_queue_read()
 17311 ms  __sfvwrite()
 17311 ms  __sfvwrite()
 17311 ms  __sfvwrite()
 17311 ms  __sfvwrite()
 17312 ms  __sfvwrite()
 17312 ms  __sfvwrite()
 17312 ms  av_readwrite_dispatch_queue_read()
 17312 ms  av_readwrite_dispatch_queue_read()
 17312 ms  __sfvwrite()
 17312 ms  __sfvwrite()
 17312 ms  __sfvwrite()
 17312 ms  __sfvwrite()
 17313 ms  __sfvwrite()
 17313 ms  __sfvwrite()
 17313 ms  av_readwrite_dispatch_queue_read()
 17313 ms  av_readwrite_dispatch_queue_read()
 17313 ms  __sfvwrite()
 17313 ms  __sfvwrite()
 17313 ms  __sfvwrite()
 17313 ms  __sfvwrite()
           /* TID 0xac4b */
 17313 ms  mach_msg_overwrite()
           /* TID 0xf41b */
 17313 ms  __sfvwrite()
 17313 ms  __sfvwrite()
           /* TID 0xac4b */
 17313 ms  mach_msg_overwrite()
           /* TID 0xb113 */
 17314 ms  __sfvwrite()
 17314 ms  __sfvwrite()
 17314 ms  __sfvwrite()
 17314 ms  __sfvwrite()
 17314 ms  __sfvwrite()
           /* TID 0xf41b */
 17314 ms  av_readwrite_dispatch_queue_read()
 17314 ms  av_readwrite_dispatch_queue_read()
           /* TID 0xb113 */
 17314 ms  __sfvwrite()
 17314 ms  __sfvwrite()
 17314 ms  __sfvwrite()
 17314 ms  __sfvwrite()
           /* TID 0xf41b */
 17314 ms  __sfvwrite()
 17314 ms  __sfvwrite()
 17314 ms  __sfvwrite()
 17314 ms  __sfvwrite()
 17314 ms  __sfvwrite()
 17314 ms  __sfvwrite()
 17315 ms  av_readwrite_dispatch_queue_read()
 17315 ms  av_readwrite_dispatch_queue_read()
 17315 ms  __sfvwrite()
 17315 ms  __sfvwrite()
 17315 ms  __sfvwrite()
 17315 ms  __sfvwrite()
 17315 ms  __sfvwrite()
 17315 ms  __sfvwrite()
 17316 ms  av_readwrite_dispatch_queue_read()
 17316 ms  av_readwrite_dispatch_queue_read()
 17316 ms  __sfvwrite()
 17316 ms  __sfvwrite()
 17316 ms  __sfvwrite()
 17316 ms  __sfvwrite()
 17317 ms  __sfvwrite()
 17317 ms  __sfvwrite()
 17317 ms  av_readwrite_dispatch_queue_read()
 17317 ms  av_readwrite_dispatch_queue_read()
 17317 ms  __sfvwrite()
 17317 ms  __sfvwrite()
 17318 ms  __sfvwrite()
 17318 ms  __sfvwrite()
 17318 ms  __sfvwrite()
 17318 ms  __sfvwrite()
 17318 ms  av_readwrite_dispatch_queue_read()
 17318 ms  av_readwrite_dispatch_queue_read()
 17318 ms  __sfvwrite()
 17318 ms  __sfvwrite()
 17318 ms  __sfvwrite()
 17318 ms  __sfvwrite()
 17319 ms  __sfvwrite()
 17319 ms  __sfvwrite()
 17320 ms  av_readwrite_dispatch_queue_read()
 17320 ms  av_readwrite_dispatch_queue_read()
 17320 ms  __sfvwrite()
 17320 ms  __sfvwrite()
 17320 ms  __sfvwrite()
 17320 ms  __sfvwrite()
 17320 ms  __sfvwrite()
 17320 ms  __sfvwrite()
 17321 ms  av_readwrite_dispatch_queue_read()
 17321 ms  av_readwrite_dispatch_queue_read()
 17321 ms  __sfvwrite()
 17321 ms  __sfvwrite()
 17321 ms  __sfvwrite()
 17321 ms  __sfvwrite()
 17321 ms  __sfvwrite()
 17321 ms  __sfvwrite()
 17322 ms  av_readwrite_dispatch_queue_read()
 17322 ms  av_readwrite_dispatch_queue_read()
 17322 ms  __sfvwrite()
 17322 ms  __sfvwrite()
 17322 ms  __sfvwrite()
 17322 ms  __sfvwrite()
 17322 ms  __sfvwrite()
 17322 ms  __sfvwrite()
 17323 ms  av_readwrite_dispatch_queue_read()
 17323 ms  av_readwrite_dispatch_queue_read()
 17323 ms  __sfvwrite()
 17323 ms  __sfvwrite()
 17323 ms  __sfvwrite()
 17323 ms  __sfvwrite()
 17323 ms  __sfvwrite()
 17323 ms  __sfvwrite()
 17323 ms  av_readwrite_dispatch_queue_read()
 17323 ms  av_readwrite_dispatch_queue_read()
 17323 ms  __sfvwrite()
 17323 ms  __sfvwrite()
 17323 ms  __sfvwrite()
 17324 ms  __sfvwrite()
 17324 ms  __sfvwrite()
 17324 ms  __sfvwrite()
 17324 ms  av_readwrite_dispatch_queue_read()
 17324 ms  av_readwrite_dispatch_queue_read()
 17324 ms  __sfvwrite()
 17324 ms  __sfvwrite()
 17324 ms  __sfvwrite()
 17324 ms  __sfvwrite()
 17325 ms  __sfvwrite()
 17325 ms  __sfvwrite()
 17325 ms  av_readwrite_dispatch_queue_read()
 17325 ms  av_readwrite_dispatch_queue_read()
 17325 ms  __sfvwrite()
 17325 ms  __sfvwrite()
 17325 ms  __sfvwrite()
 17325 ms  __sfvwrite()
 17326 ms  __sfvwrite()
 17326 ms  __sfvwrite()
 17326 ms  av_readwrite_dispatch_queue_read()
 17326 ms  av_readwrite_dispatch_queue_read()
 17326 ms  __sfvwrite()
 17326 ms  __sfvwrite()
 17326 ms  __sfvwrite()
 17326 ms  __sfvwrite()
 17327 ms  __sfvwrite()
 17327 ms  __sfvwrite()
 17327 ms  av_readwrite_dispatch_queue_read()
 17327 ms  av_readwrite_dispatch_queue_read()
 17327 ms  __sfvwrite()
 17327 ms  __sfvwrite()
 17328 ms  __sfvwrite()
 17328 ms  __sfvwrite()
 17328 ms  __sfvwrite()
 17328 ms  __sfvwrite()
 17328 ms  av_readwrite_dispatch_queue_read()
 17328 ms  av_readwrite_dispatch_queue_read()
 17328 ms  __sfvwrite()
 17328 ms  __sfvwrite()
 17329 ms  __sfvwrite()
 17329 ms  __sfvwrite()
 17329 ms  av_readwrite_dispatch_queue_read()
 17329 ms     | av_readwrite_dispatch_queue_read()
 17329 ms     | xpc_connection_send_message_with_reply_sync()
 17329 ms     |    | dispatch_mach_send_with_result_and_wait_for_reply()
 17329 ms     |    |    | mach_msg_overwrite()
 17330 ms  __sfvwrite()
 17330 ms  __sfvwrite()
 17332 ms  av_readwrite_dispatch_queue_read()
 17332 ms  av_readwrite_dispatch_queue_read()
 17332 ms  av_readwrite_dispatch_queue_read()
 17332 ms  av_readwrite_dispatch_queue_read()
 17332 ms  av_readwrite_dispatch_queue_read()
 17332 ms  av_readwrite_dispatch_queue_read()
 17332 ms  __sfvwrite()
 17332 ms  __sfvwrite()
 17332 ms  __sfvwrite()
 17332 ms  __sfvwrite()
 17332 ms  __sfvwrite()
 17332 ms  __sfvwrite()
 17333 ms  av_readwrite_dispatch_queue_read()
 17333 ms  av_readwrite_dispatch_queue_read()
 17333 ms  __sfvwrite()
 17333 ms  __sfvwrite()
 17333 ms  __sfvwrite()
 17333 ms  __sfvwrite()
 17333 ms  __sfvwrite()
 17333 ms  __sfvwrite()
 17333 ms  av_readwrite_dispatch_queue_read()
 17333 ms  av_readwrite_dispatch_queue_read()
 17334 ms  __sfvwrite()
 17334 ms  __sfvwrite()
 17334 ms  __sfvwrite()
 17334 ms  __sfvwrite()
 17334 ms  __sfvwrite()
 17334 ms  __sfvwrite()
 17334 ms  av_readwrite_dispatch_queue_read()
 17334 ms  av_readwrite_dispatch_queue_read()
 17334 ms  __sfvwrite()
 17334 ms  __sfvwrite()
 17334 ms  __sfvwrite()
 17334 ms  __sfvwrite()
 17335 ms  __sfvwrite()
 17335 ms  __sfvwrite()
 17335 ms  av_readwrite_dispatch_queue_read()
 17335 ms  av_readwrite_dispatch_queue_read()
 17335 ms  __sfvwrite()
 17335 ms  __sfvwrite()
 17335 ms  __sfvwrite()
 17336 ms  __sfvwrite()
 17336 ms  __sfvwrite()
 17336 ms  __sfvwrite()
 17336 ms  av_readwrite_dispatch_queue_read()
 17336 ms  av_readwrite_dispatch_queue_read()
 17336 ms  __sfvwrite()
 17336 ms  __sfvwrite()
 17336 ms  __sfvwrite()
 17336 ms  __sfvwrite()
 17336 ms  av_readwrite_dispatch_queue_read()
 17336 ms  av_readwrite_dispatch_queue_read()
 17337 ms  av_readwrite_dispatch_queue_read()
 17337 ms  __sfvwrite()
 17337 ms  __sfvwrite()
 17337 ms  av_readwrite_dispatch_queue_read()
 17337 ms  av_readwrite_dispatch_queue_read()
 17337 ms  __sfvwrite()
 17337 ms  __sfvwrite()
 17337 ms  __sfvwrite()
 17337 ms  __sfvwrite()
 17338 ms  __sfvwrite()
 17338 ms  __sfvwrite()
 17338 ms  av_readwrite_dispatch_queue_read()
 17338 ms  av_readwrite_dispatch_queue_read()
 17338 ms  __sfvwrite()
 17338 ms  __sfvwrite()
 17338 ms  __sfvwrite()
 17338 ms  __sfvwrite()
 17339 ms  __sfvwrite()
 17339 ms  __sfvwrite()
 17339 ms  av_readwrite_dispatch_queue_read()
 17339 ms  av_readwrite_dispatch_queue_read()
 17339 ms  __sfvwrite()
 17339 ms  __sfvwrite()
 17339 ms  __sfvwrite()
 17339 ms  __sfvwrite()
 17340 ms  __sfvwrite()
 17340 ms  __sfvwrite()
 17340 ms  av_readwrite_dispatch_queue_read()
 17340 ms  av_readwrite_dispatch_queue_read()
 17340 ms  __sfvwrite()
 17340 ms  __sfvwrite()
 17340 ms  __sfvwrite()
 17340 ms  __sfvwrite()
 17341 ms  __sfvwrite()
 17341 ms  __sfvwrite()
 17341 ms  av_readwrite_dispatch_queue_read()
 17341 ms  av_readwrite_dispatch_queue_read()
 17341 ms  __sfvwrite()
 17341 ms  __sfvwrite()
 17341 ms  __sfvwrite()
 17341 ms  __sfvwrite()
 17342 ms  __sfvwrite()
 17342 ms  __sfvwrite()
 17343 ms  av_readwrite_dispatch_queue_read()
 17343 ms  av_readwrite_dispatch_queue_read()
 17343 ms  __sfvwrite()
 17343 ms  __sfvwrite()
 17343 ms  __sfvwrite()
 17343 ms  __sfvwrite()
 17343 ms  __sfvwrite()
 17343 ms  __sfvwrite()
 17343 ms  av_readwrite_dispatch_queue_read()
 17344 ms  av_readwrite_dispatch_queue_read()
 17344 ms  __sfvwrite()
 17344 ms  __sfvwrite()
 17344 ms  __sfvwrite()
 17344 ms  __sfvwrite()
 17344 ms  __sfvwrite()
 17344 ms  __sfvwrite()
 17345 ms  av_readwrite_dispatch_queue_read()
 17345 ms  av_readwrite_dispatch_queue_read()
 17345 ms  __sfvwrite()
 17345 ms  __sfvwrite()
 17345 ms  __sfvwrite()
 17345 ms  __sfvwrite()
 17345 ms  __sfvwrite()
 17345 ms  __sfvwrite()
 17345 ms  av_readwrite_dispatch_queue_read()
 17345 ms  av_readwrite_dispatch_queue_read()
 17345 ms  av_readwrite_dispatch_queue_read()
 17345 ms  av_readwrite_dispatch_queue_read()
 17345 ms  __sfvwrite()
 17345 ms  __sfvwrite()
 17346 ms  __sfvwrite()
 17346 ms  __sfvwrite()
 17346 ms  __sfvwrite()
 17346 ms  __sfvwrite()
 17346 ms  av_readwrite_dispatch_queue_read()
 17346 ms  av_readwrite_dispatch_queue_read()
 17346 ms  __sfvwrite()
 17346 ms  __sfvwrite()
 17346 ms  __sfvwrite()
 17346 ms  __sfvwrite()
 17347 ms  __sfvwrite()
 17347 ms  __sfvwrite()
 17347 ms  av_readwrite_dispatch_queue_read()
 17347 ms  av_readwrite_dispatch_queue_read()
 17348 ms  __sfvwrite()
 17348 ms  __sfvwrite()
 17348 ms  __sfvwrite()
 17348 ms  __sfvwrite()
 17348 ms  __sfvwrite()
 17348 ms  __sfvwrite()
 17348 ms  av_readwrite_dispatch_queue_read()
 17348 ms  av_readwrite_dispatch_queue_read()
 17348 ms  __sfvwrite()
 17349 ms  __sfvwrite()
 17349 ms  __sfvwrite()
 17349 ms  __sfvwrite()
 17350 ms  __sfvwrite()
 17350 ms  __sfvwrite()
 17350 ms  av_readwrite_dispatch_queue_read()
 17350 ms  av_readwrite_dispatch_queue_read()
 17350 ms  __sfvwrite()
 17350 ms  __sfvwrite()
 17351 ms  __sfvwrite()
 17351 ms  __sfvwrite()
 17351 ms  __sfvwrite()
 17351 ms  __sfvwrite()
 17352 ms  av_readwrite_dispatch_queue_read()
 17352 ms  av_readwrite_dispatch_queue_read()
 17352 ms  __sfvwrite()
 17352 ms  __sfvwrite()
 17352 ms  __sfvwrite()
 17352 ms  __sfvwrite()
 17352 ms  __sfvwrite()
 17352 ms  __sfvwrite()
 17352 ms  av_readwrite_dispatch_queue_read()
 17353 ms  av_readwrite_dispatch_queue_read()
 17353 ms  __sfvwrite()
 17353 ms  __sfvwrite()
 17353 ms  __sfvwrite()
 17353 ms  __sfvwrite()
 17353 ms  __sfvwrite()
 17353 ms  __sfvwrite()
 17354 ms  av_readwrite_dispatch_queue_read()
 17354 ms  av_readwrite_dispatch_queue_read()
 17357 ms  __sfvwrite()
 17357 ms  __sfvwrite()
 17357 ms  __sfvwrite()
 17357 ms  __sfvwrite()
 17357 ms  __sfvwrite()
 17357 ms  __sfvwrite()
 17358 ms  av_readwrite_dispatch_queue_read()
 17358 ms  av_readwrite_dispatch_queue_read()
 17358 ms  __sfvwrite()
 17358 ms  __sfvwrite()
 17358 ms  __sfvwrite()
 17358 ms  __sfvwrite()
 17358 ms  __sfvwrite()
 17358 ms  __sfvwrite()
 17359 ms  av_readwrite_dispatch_queue_read()
 17359 ms  av_readwrite_dispatch_queue_read()
 17359 ms  __sfvwrite()
 17359 ms  __sfvwrite()
 17359 ms  __sfvwrite()
 17359 ms  __sfvwrite()
 17359 ms  av_readwrite_dispatch_queue_read()
 17359 ms     | av_readwrite_dispatch_queue_read()
 17359 ms     | xpc_connection_send_message_with_reply_sync()
 17359 ms     |    | dispatch_mach_send_with_result_and_wait_for_reply()
 17359 ms     |    |    | mach_msg_overwrite()
 17360 ms  __sfvwrite()
 17360 ms  __sfvwrite()
 17360 ms  av_readwrite_dispatch_queue_read()
 17361 ms  av_readwrite_dispatch_queue_read()
 17361 ms  __sfvwrite()
 17361 ms  __sfvwrite()
 17361 ms  __sfvwrite()
 17361 ms  __sfvwrite()
 17361 ms  __sfvwrite()
 17361 ms  __sfvwrite()
 17361 ms  av_readwrite_dispatch_queue_read()
 17361 ms  av_readwrite_dispatch_queue_read()
 17362 ms  __sfvwrite()
 17362 ms  __sfvwrite()
 17362 ms  __sfvwrite()
 17362 ms  __sfvwrite()
 17362 ms  __sfvwrite()
 17362 ms  __sfvwrite()
 17363 ms  av_readwrite_dispatch_queue_read()
 17363 ms  av_readwrite_dispatch_queue_read()
 17363 ms  __sfvwrite()
 17363 ms  __sfvwrite()
 17363 ms  __sfvwrite()
 17363 ms  __sfvwrite()
 17363 ms  __sfvwrite()
 17363 ms  __sfvwrite()
 17363 ms  av_readwrite_dispatch_queue_read()
 17363 ms  av_readwrite_dispatch_queue_read()
 17364 ms  __sfvwrite()
 17364 ms  __sfvwrite()
 17364 ms  __sfvwrite()
 17364 ms  __sfvwrite()
 17364 ms  __sfvwrite()
 17364 ms  __sfvwrite()
 17364 ms  av_readwrite_dispatch_queue_read()
 17364 ms  av_readwrite_dispatch_queue_read()
 17364 ms  __sfvwrite()
 17364 ms  __sfvwrite()
 17364 ms  __sfvwrite()
 17364 ms  __sfvwrite()
 17365 ms  __sfvwrite()
 17365 ms  __sfvwrite()
 17365 ms  av_readwrite_dispatch_queue_read()
 17365 ms  av_readwrite_dispatch_queue_read()
 17365 ms  __sfvwrite()
 17365 ms  __sfvwrite()
 17365 ms  __sfvwrite()
 17365 ms  __sfvwrite()
 17366 ms  __sfvwrite()
 17366 ms  __sfvwrite()
 17366 ms  av_readwrite_dispatch_queue_read()
 17366 ms  av_readwrite_dispatch_queue_read()
 17366 ms  __sfvwrite()
 17366 ms  __sfvwrite()
 17367 ms  __sfvwrite()
 17367 ms  __sfvwrite()
 17367 ms  __sfvwrite()
 17367 ms  __sfvwrite()
 17368 ms  av_readwrite_dispatch_queue_read()
 17368 ms  av_readwrite_dispatch_queue_read()
 17368 ms  __sfvwrite()
 17368 ms  __sfvwrite()
 17368 ms  __sfvwrite()
 17368 ms  __sfvwrite()
 17368 ms  __sfvwrite()
 17368 ms  __sfvwrite()
 17369 ms  av_readwrite_dispatch_queue_read()
 17369 ms  av_readwrite_dispatch_queue_read()
 17369 ms  __sfvwrite()
 17369 ms  __sfvwrite()
 17369 ms  __sfvwrite()
 17369 ms  __sfvwrite()
 17369 ms  __sfvwrite()
 17369 ms  __sfvwrite()
 17370 ms  av_readwrite_dispatch_queue_read()
 17370 ms  av_readwrite_dispatch_queue_read()
 17370 ms  __sfvwrite()
 17370 ms  __sfvwrite()
 17370 ms  __sfvwrite()
 17370 ms  __sfvwrite()
 17370 ms  __sfvwrite()
 17370 ms  __sfvwrite()
 17371 ms  av_readwrite_dispatch_queue_read()
 17371 ms  av_readwrite_dispatch_queue_read()
 17371 ms  __sfvwrite()
 17371 ms  __sfvwrite()
 17371 ms  __sfvwrite()
 17371 ms  __sfvwrite()
 17371 ms  __sfvwrite()
 17371 ms  __sfvwrite()
 17372 ms  av_readwrite_dispatch_queue_read()
 17372 ms  av_readwrite_dispatch_queue_read()
 17372 ms  __sfvwrite()
 17372 ms  __sfvwrite()
 17372 ms  __sfvwrite()
 17372 ms  __sfvwrite()
 17372 ms  __sfvwrite()
 17372 ms  __sfvwrite()
 17373 ms  av_readwrite_dispatch_queue_read()
 17373 ms  av_readwrite_dispatch_queue_read()
 17373 ms  __sfvwrite()
 17373 ms  __sfvwrite()
 17373 ms  __sfvwrite()
 17373 ms  __sfvwrite()
 17373 ms  __sfvwrite()
 17373 ms  __sfvwrite()
 17374 ms  av_readwrite_dispatch_queue_read()
 17374 ms  av_readwrite_dispatch_queue_read()
 17374 ms  __sfvwrite()
 17374 ms  __sfvwrite()
 17374 ms  __sfvwrite()
 17374 ms  __sfvwrite()
 17374 ms  __sfvwrite()
 17374 ms  __sfvwrite()
 17375 ms  av_readwrite_dispatch_queue_read()
 17375 ms  av_readwrite_dispatch_queue_read()
 17375 ms  __sfvwrite()
 17375 ms  __sfvwrite()
 17375 ms  __sfvwrite()
 17375 ms  __sfvwrite()
 17375 ms  __sfvwrite()
 17375 ms  __sfvwrite()
 17376 ms  av_readwrite_dispatch_queue_read()
 17376 ms  av_readwrite_dispatch_queue_read()
 17376 ms  __sfvwrite()
 17376 ms  __sfvwrite()
 17376 ms  __sfvwrite()
 17376 ms  __sfvwrite()
 17376 ms  __sfvwrite()
 17376 ms  __sfvwrite()
 17377 ms  av_readwrite_dispatch_queue_read()
 17377 ms  av_readwrite_dispatch_queue_read()
 17377 ms  __sfvwrite()
 17377 ms  __sfvwrite()
 17377 ms  __sfvwrite()
 17377 ms  __sfvwrite()
 17378 ms  __sfvwrite()
 17378 ms  __sfvwrite()
 17378 ms  av_readwrite_dispatch_queue_read()
 17378 ms  av_readwrite_dispatch_queue_read()
 17378 ms  __sfvwrite()
 17378 ms  __sfvwrite()
 17378 ms  __sfvwrite()
 17378 ms  __sfvwrite()
 17379 ms  __sfvwrite()
 17379 ms  __sfvwrite()
 17379 ms  av_readwrite_dispatch_queue_read()
 17379 ms  av_readwrite_dispatch_queue_read()
 17379 ms  __sfvwrite()
 17379 ms  __sfvwrite()
 17379 ms  __sfvwrite()
 17379 ms  __sfvwrite()
 17380 ms  __sfvwrite()
 17380 ms  __sfvwrite()
 17380 ms  av_readwrite_dispatch_queue_read()
 17380 ms  av_readwrite_dispatch_queue_read()
 17380 ms  __sfvwrite()
 17380 ms  __sfvwrite()
 17380 ms  __sfvwrite()
 17380 ms  __sfvwrite()
 17381 ms  __sfvwrite()
 17381 ms  __sfvwrite()
 17381 ms  av_readwrite_dispatch_queue_read()
 17381 ms  av_readwrite_dispatch_queue_read()
 17381 ms  __sfvwrite()
 17381 ms  __sfvwrite()
 17381 ms  __sfvwrite()
 17381 ms  __sfvwrite()
 17382 ms  __sfvwrite()
 17382 ms  __sfvwrite()
 17382 ms  av_readwrite_dispatch_queue_read()
 17382 ms  av_readwrite_dispatch_queue_read()
 17382 ms  __sfvwrite()
 17382 ms  __sfvwrite()
 17382 ms  __sfvwrite()
 17382 ms  __sfvwrite()
 17383 ms  __sfvwrite()
 17383 ms  __sfvwrite()
 17384 ms  av_readwrite_dispatch_queue_read()
 17384 ms  av_readwrite_dispatch_queue_read()
 17384 ms  __sfvwrite()
 17384 ms  __sfvwrite()
 17384 ms  __sfvwrite()
 17384 ms  __sfvwrite()
 17384 ms  __sfvwrite()
 17384 ms  __sfvwrite()
 17385 ms  av_readwrite_dispatch_queue_read()
 17385 ms  av_readwrite_dispatch_queue_read()
 17385 ms  __sfvwrite()
 17385 ms  __sfvwrite()
 17385 ms  __sfvwrite()
 17385 ms  __sfvwrite()
 17385 ms  __sfvwrite()
 17385 ms  __sfvwrite()
 17386 ms  av_readwrite_dispatch_queue_read()
 17386 ms  av_readwrite_dispatch_queue_read()
 17386 ms  __sfvwrite()
 17386 ms  __sfvwrite()
 17386 ms  __sfvwrite()
 17386 ms  __sfvwrite()
 17386 ms  __sfvwrite()
 17387 ms  __sfvwrite()
 17387 ms  av_readwrite_dispatch_queue_read()
 17387 ms  av_readwrite_dispatch_queue_read()
 17387 ms  av_readwrite_dispatch_queue_read()
 17387 ms  av_readwrite_dispatch_queue_read()
 17387 ms  __sfvwrite()
 17387 ms  __sfvwrite()
 17388 ms  __sfvwrite()
 17388 ms  __sfvwrite()
 17388 ms  av_readwrite_dispatch_queue_read()
 17388 ms     | av_readwrite_dispatch_queue_read()
 17388 ms     | xpc_connection_send_message_with_reply_sync()
 17388 ms     |    | dispatch_mach_send_with_result_and_wait_for_reply()
 17388 ms     |    |    | mach_msg_overwrite()
 17389 ms  __sfvwrite()
 17389 ms  __sfvwrite()
 17389 ms  av_readwrite_dispatch_queue_read()
 17389 ms  av_readwrite_dispatch_queue_read()
 17389 ms  __sfvwrite()
 17389 ms  __sfvwrite()
 17389 ms  __sfvwrite()
 17389 ms  __sfvwrite()
 17390 ms  __sfvwrite()
 17390 ms  __sfvwrite()
 17390 ms  av_readwrite_dispatch_queue_read()
 17390 ms  av_readwrite_dispatch_queue_read()
 17390 ms  __sfvwrite()
 17390 ms  __sfvwrite()
 17390 ms  __sfvwrite()
 17390 ms  __sfvwrite()
 17391 ms  __sfvwrite()
 17391 ms  __sfvwrite()
 17391 ms  av_readwrite_dispatch_queue_read()
 17391 ms  av_readwrite_dispatch_queue_read()
 17391 ms  __sfvwrite()
 17391 ms  __sfvwrite()
 17391 ms  __sfvwrite()
 17391 ms  __sfvwrite()
 17391 ms  __sfvwrite()
 17391 ms  __sfvwrite()
 17392 ms  av_readwrite_dispatch_queue_read()
 17392 ms  av_readwrite_dispatch_queue_read()
 17392 ms  __sfvwrite()
 17392 ms  __sfvwrite()
 17392 ms  __sfvwrite()
 17392 ms  __sfvwrite()
 17392 ms  __sfvwrite()
 17392 ms  __sfvwrite()
 17393 ms  av_readwrite_dispatch_queue_read()
 17393 ms  av_readwrite_dispatch_queue_read()
 17393 ms  __sfvwrite()
 17393 ms  __sfvwrite()
 17393 ms  __sfvwrite()
 17393 ms  __sfvwrite()
 17393 ms  __sfvwrite()
 17393 ms  __sfvwrite()
 17393 ms  av_readwrite_dispatch_queue_read()
 17393 ms  av_readwrite_dispatch_queue_read()
 17394 ms  __sfvwrite()
 17394 ms  __sfvwrite()
 17394 ms  __sfvwrite()
 17394 ms  __sfvwrite()
 17394 ms  __sfvwrite()
 17394 ms  __sfvwrite()
 17394 ms  av_readwrite_dispatch_queue_read()
 17394 ms  av_readwrite_dispatch_queue_read()
 17394 ms  __sfvwrite()
 17394 ms  __sfvwrite()
 17394 ms  __sfvwrite()
 17394 ms  __sfvwrite()
 17395 ms  __sfvwrite()
 17395 ms  __sfvwrite()
 17395 ms  av_readwrite_dispatch_queue_read()
 17395 ms  av_readwrite_dispatch_queue_read()
 17395 ms  __sfvwrite()
 17395 ms  __sfvwrite()
 17395 ms  __sfvwrite()
 17395 ms  __sfvwrite()
 17396 ms  __sfvwrite()
 17396 ms  __sfvwrite()
 17396 ms  av_readwrite_dispatch_queue_read()
 17396 ms  av_readwrite_dispatch_queue_read()
 17396 ms  __sfvwrite()
 17396 ms  __sfvwrite()
 17396 ms  __sfvwrite()
 17396 ms  __sfvwrite()
 17396 ms  __sfvwrite()
 17396 ms  __sfvwrite()
 17397 ms  av_readwrite_dispatch_queue_read()
 17397 ms  av_readwrite_dispatch_queue_read()
 17397 ms  __sfvwrite()
 17397 ms  __sfvwrite()
 17397 ms  __sfvwrite()
 17397 ms  __sfvwrite()
 17397 ms  __sfvwrite()
 17397 ms  __sfvwrite()
 17398 ms  av_readwrite_dispatch_queue_read()
 17398 ms  av_readwrite_dispatch_queue_read()
 17398 ms  __sfvwrite()
 17398 ms  __sfvwrite()
 17398 ms  __sfvwrite()
 17398 ms  __sfvwrite()
 17398 ms  __sfvwrite()
 17398 ms  __sfvwrite()
 17399 ms  av_readwrite_dispatch_queue_read()
 17399 ms  av_readwrite_dispatch_queue_read()
 17399 ms  __sfvwrite()
 17399 ms  __sfvwrite()
 17399 ms  __sfvwrite()
 17399 ms  __sfvwrite()
 17399 ms  __sfvwrite()
 17399 ms  __sfvwrite()
 17400 ms  av_readwrite_dispatch_queue_read()
 17400 ms  av_readwrite_dispatch_queue_read()
 17400 ms  __sfvwrite()
 17400 ms  __sfvwrite()
 17400 ms  __sfvwrite()
 17400 ms  __sfvwrite()
 17400 ms  __sfvwrite()
 17400 ms  __sfvwrite()
 17400 ms  av_readwrite_dispatch_queue_read()
 17400 ms  av_readwrite_dispatch_queue_read()
 17401 ms  __sfvwrite()
 17401 ms  __sfvwrite()
 17401 ms  __sfvwrite()
 17401 ms  __sfvwrite()
 17401 ms  __sfvwrite()
 17401 ms  __sfvwrite()
 17402 ms  av_readwrite_dispatch_queue_read()
 17402 ms  av_readwrite_dispatch_queue_read()
 17402 ms  __sfvwrite()
 17402 ms  __sfvwrite()
 17402 ms  __sfvwrite()
 17402 ms  __sfvwrite()
 17402 ms  __sfvwrite()
 17402 ms  __sfvwrite()
 17403 ms  av_readwrite_dispatch_queue_read()
 17403 ms  av_readwrite_dispatch_queue_read()
 17403 ms  __sfvwrite()
 17403 ms  __sfvwrite()
 17403 ms  __sfvwrite()
 17403 ms  __sfvwrite()
 17403 ms  __sfvwrite()
 17403 ms  __sfvwrite()
 17403 ms  av_readwrite_dispatch_queue_read()
 17403 ms  av_readwrite_dispatch_queue_read()
 17403 ms  __sfvwrite()
 17403 ms  __sfvwrite()
 17403 ms  __sfvwrite()
 17403 ms  __sfvwrite()
 17404 ms  __sfvwrite()
 17404 ms  __sfvwrite()
 17404 ms  av_readwrite_dispatch_queue_read()
 17404 ms  av_readwrite_dispatch_queue_read()
 17404 ms  __sfvwrite()
 17404 ms  __sfvwrite()
 17404 ms  __sfvwrite()
 17404 ms  __sfvwrite()
 17405 ms  __sfvwrite()
 17405 ms  __sfvwrite()
 17405 ms  __sfvwrite()
 17405 ms  __sfvwrite()
 17405 ms  __sfvwrite()
 17405 ms  __sfvwrite()
           /* TID 0xe903 */
 17438 ms  mach_msg_overwrite()
           /* TID 0xf123 */
 17438 ms  send(sockfd=0x9, buf=0x16e4f5cb6, len=0x1, flags=0x0)
 17438 ms     | __sendto()
 17438 ms  mach_msg_overwrite()
 17438 ms  mach_msg_overwrite()
 17440 ms  send(sockfd=0xb, buf=0xe5cf00000, len=0x206, flags=0x0)
 17440 ms     | __sendto()
 17441 ms  mach_msg_overwrite()
           /* TID 0xe903 */
 17448 ms  mach_msg_overwrite()
           /* TID 0xf123 */
 17449 ms  send(sockfd=0x9, buf=0x16e4f5cb6, len=0x1, flags=0x0)
 17449 ms     | __sendto()
 17449 ms  mach_msg_overwrite()
 17449 ms  mach_msg_overwrite()
 17450 ms  send(sockfd=0xb, buf=0xe5cf20000, len=0x6, flags=0x0)
 17450 ms     | __sendto()
 17451 ms  mach_msg_overwrite()
 17617 ms  send(sockfd=0xb, buf=0xe5cf40000, len=0xd14d, flags=0x0)
 17617 ms     | __sendto()
 17618 ms  mach_msg_overwrite()
 17670 ms  send(sockfd=0xb, buf=0xe5cf60000, len=0xd0ea, flags=0x0)
 17670 ms     | __sendto()
 17671 ms  mach_msg_overwrite()
 17722 ms  send(sockfd=0xb, buf=0xe5cf80000, len=0xd062, flags=0x0)
 17723 ms     | __sendto()
 17723 ms  mach_msg_overwrite()
 17775 ms  send(sockfd=0xb, buf=0xe5cfa0000, len=0xd20e, flags=0x0)
 17775 ms     | __sendto()
 17776 ms  mach_msg_overwrite()
 17828 ms  send(sockfd=0xb, buf=0xe5cfc0000, len=0xd22c, flags=0x0)
 17828 ms     | __sendto()
 17829 ms  mach_msg_overwrite()
 17881 ms  send(sockfd=0xb, buf=0xe5cfe0000, len=0xd22c, flags=0x0)
 17881 ms     | __sendto()
 17882 ms  mach_msg_overwrite()
 17934 ms  send(sockfd=0xb, buf=0xe5cf00000, len=0xd294, flags=0x0)
 17934 ms     | __sendto()
 17934 ms  mach_msg_overwrite()
 17986 ms  send(sockfd=0xb, buf=0xe5cf20000, len=0xd23c, flags=0x0)
 17986 ms     | __sendto()
 17988 ms  mach_msg_overwrite()
 18039 ms  send(sockfd=0xb, buf=0xe5cf40000, len=0xd2b9, flags=0x0)
 18039 ms     | __sendto()
 18040 ms  mach_msg_overwrite()
 18092 ms  send(sockfd=0xb, buf=0xe5cf60000, len=0xd315, flags=0x0)
 18092 ms     | __sendto()
 18093 ms  mach_msg_overwrite()
 18145 ms  send(sockfd=0xb, buf=0xe5cf80000, len=0xd340, flags=0x0)
 18145 ms     | __sendto()
 18146 ms  mach_msg_overwrite()
 18197 ms  send(sockfd=0xb, buf=0xe5cfa0000, len=0xd2c2, flags=0x0)
 18197 ms     | __sendto()
 18198 ms  mach_msg_overwrite()
 18250 ms  send(sockfd=0xb, buf=0xe5cfc0000, len=0xd38a, flags=0x0)
 18250 ms     | __sendto()
 18251 ms  mach_msg_overwrite()
 18303 ms  send(sockfd=0xb, buf=0xe5cfe0000, len=0xd2a8, flags=0x0)
 18303 ms     | __sendto()
 18303 ms  mach_msg_overwrite()
 18356 ms  send(sockfd=0xb, buf=0xe5cf00000, len=0xd330, flags=0x0)
```

# Brain time

Now using `frida-trace`

This is very promising. I made a custom hook for `libsystem_c.dylib -> send` and am getting the traffic from the camera to the phone including JPEGs:
```js
/*
 * Auto-generated by Frida. Please modify to match the signature of send.
 * This stub is currently auto-generated from manpages when available.
 *
 * For full API reference, see: https://frida.re/docs/javascript-api/
 */

defineHandler({
  onEnter(log, args, state) {
    log(`send(sockfd=${args[0]}, buf=${args[1]}, len=${args[2]}, flags=${args[3]})`);

    log("HELLO PEOPLE");

    const p = args[1];
 
    log(hexdump(p, {
        length: args[2].toInt32(),
        ansi: true
    }));
  },

  onLeave(log, retval, state) {
  }
});
```

```
106490 ms  send(sockfd=0x9, buf=0x16e4f5cb6, len=0x1, flags=0x0)
106490 ms  HELLO PEOPLE
106490 ms              0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
16e4f5cb6  72                                               r
106490 ms     | __sendto()
106490 ms  mach_msg_overwrite()
106490 ms  mach_msg_overwrite()
106492 ms  send(sockfd=0xb, buf=0xe5cf00000, len=0x206, flags=0x0)
106492 ms  HELLO PEOPLE
106492 ms              0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e5cf00000  bb aa 05 00 02 00 01 44 45 50 53 54 45 43 48 00  .......DEPSTECH.
e5cf00010  00 00 00 00 00 00 00 55 45 31 33 30 44 00 00 00  .......UE130D...
e5cf00020  00 00 00 00 00 00 00 56 65 72 2e 31 2e 30 2e 37  .......Ver.1.0.7
e5cf00030  35 00 00 00 00 00 00 01 13 60 b3 00 00 00 00 00  5........`......
e5cf00040  55 0f 0e 9a 90 0c 37 1f 3d 4c 5d 38 47 3b 3f 39  U.....7.=L]8G;?9
e5cf00050  02 00 08 00 08 00 08 00 00 00 00 00 00 00 00 00  ................
e5cf00060  00 00 00 00 02 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf00070  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf00080  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf00090  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf000a0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf000b0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf000c0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf000d0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf000e0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf000f0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf00100  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf00110  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf00120  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf00130  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf00140  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf00150  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf00160  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf00170  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf00180  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf00190  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf001a0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf001b0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf001c0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf001d0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf001e0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf001f0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e5cf00200  ff 5a 00 15 40 40                                .Z..@@
106496 ms     | __sendto()
106496 ms  mach_msg_overwrite()
           /* TID 0xe903 */
106503 ms  mach_msg_overwrite()
           /* TID 0xb993 */
106503 ms  send(sockfd=0x9, buf=0x16e4f5cb6, len=0x1, flags=0x0)
106503 ms  HELLO PEOPLE
106503 ms              0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
16e4f5cb6  72                                               r
106503 ms     | __sendto()
106503 ms  mach_msg_overwrite()
106503 ms  mach_msg_overwrite()
106505 ms  send(sockfd=0xb, buf=0xe5cf20000, len=0x6, flags=0x0)
106505 ms  HELLO PEOPLE
106505 ms              0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e5cf20000  bb aa 06 00 00 00                                ......
106505 ms     | __sendto()
106505 ms  mach_msg_overwrite()
106668 ms  send(sockfd=0xb, buf=0xe5cf40000, len=0xc0e7, flags=0x0)
106668 ms  HELLO PEOPLE
106668 ms              0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e5cf40000  aa bb 0a fb 01 00 00 00 9b 4f fb 9a ff d8 ff e0  .........O......
e5cf40010  00 10 4a 46 49 46 00 01 02 01 00 48 00 48 00 00  ..JFIF.....H.H..
```

Wow I love applesauce
```js
_ZNK13CoreAnalytics6Client15sendEventAlwaysENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS1_8functionIFN10applesauce3xpc6objectEvEEE18XPCMessagePriority18EventPayloadFormat
```

`s10PegasusAPI44Apple_Parsec_Siri_V2alpha_RewrittenUtteranceV11rewriteTypeAA0c1_d1_e1_f8_RewriteJ0OvM` ??

This might be a problem:
```js
Warning: Skipping "_ZN16IOUSBDeviceClass20deviceGetDeviceSpeedEPvPh": unable to intercept function at 0xf428bf0103f91f6c; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass28deviceUSBDeviceAbortPipeZeroEPv": unable to intercept function at 0xe601348103f9229c; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass24interfaceReadPipeAsyncTOEPvhS0_jjjPFvS0_iS0_ES0_": unable to intercept function at 0xba3c450103f96f5c; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass19deviceUSBDeviceOpenEPv": unable to intercept function at 0xbf21388103f91dd8; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass22interfaceSetIdlePolicyEPvjj": unable to intercept function at 0x173d9d0103f972b4; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass25interfaceAbortStreamsPipeEPvhj": unable to intercept function at 0x72158b0103f97518; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass20deviceUSBDeviceCloseEPv": unable to intercept function at 0xfc11ba0103f91e04; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass32interfaceGetEndpointPropertiesV3EPvP23IOUSBEndpointProperties": unable to intercept function at 0xaa20020103f97388; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass37interfaceLowLatencyReadIsochPipeAsyncEPvhS0_yjjP24IOUSBLowLatencyIsocFramePFvS0_iS0_ES0_": unable to intercept function at 0x223ce8103f970cc; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass29interfaceGetConfiguredStreamsEPvhPj": unable to intercept function at 0xae5fe08103f97418; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass24deviceGetDeviceAsyncPortEPv": unable to intercept function at 0x3e14fc8103f91db0; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass23deviceGetDeviceSubClassEPvPh": unable to intercept function at 0x737bb48103f91e54; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass27interfaceGetInterfaceNumberEPvPh": unable to intercept function at 0xab28428103f96a3c; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass27interfaceWriteStreamsPipeTOEPvhjS0_jjj": unable to intercept function at 0xdf6da58103f97478; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass9ResetPipeEh": unable to intercept function at 0x505908103f952bc; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass22deviceSetConfigurationEPvh": unable to intercept function at 0x77465a8103f92034; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass28interfaceSetDeviceIdlePolicyEPvj": unable to intercept function at 0xf2526a0103f97608; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass31deviceGetDeviceAsyncEventSourceEPv": unable to intercept function at 0x7c76ee0103f91d60; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass10deviceStopEPv": unable to intercept function at 0x135838103f91d10; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass31interfaceLowLatencyCreateBufferEPvPS0_yj": unable to intercept function at 0x7801fd0103f9713c; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass22interfaceSetPipePolicyEPvhth": unable to intercept function at 0x8f58948103f9704c; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass14interfaceProbeEPvPK14__CFDictionaryjPi": unable to intercept function at 0x7279420103f967b8; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass34deviceCreateDeviceAsyncEventSourceEPvPP17__CFRunLoopSource": unable to intercept function at 0xe838698103f91d38; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass28deviceGetExtraPowerAllocatedEPvjPj": unable to intercept function at 0x3738688103f924a4; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass32interfaceRegisterForNotificationEPvyPFvS0_iS0_S0_ES0_Py": unable to intercept function at 0x2950568103f97548; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass29interfaceGetInterfaceProtocolEPvPh": unable to intercept function at 0x910430103f96974; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass26interfaceReadStreamsPipeTOEPvhjS0_Pjjj": unable to intercept function at 0x7932610103f97448; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass31deviceGetBusFrameNumberWithTimeEPvPyP12UnsignedWide": unable to intercept function at 0xdf06bc0103f923e4; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass20deviceGetDeviceClassEPvPh": unable to intercept function at 0x4638588103f91e2c; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass34interfaceGetBusFrameNumberWithTimeEPvPyP12UnsignedWide": unable to intercept function at 0x2a585a0103f97284; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass24interfaceGetNumEndpointsEPvPh": unable to intercept function at 0x8351408103f96a8c; please file a bug
Warning: Skipping "_ZN13IOUSBIUnknown14genericReleaseEPv": unable to intercept function at 0x1b7c1b0103f8f29c; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass22interfaceGetLocationIDEPvPj": unable to intercept function at 0x787a7d8103f96ab4; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass30interfaceSetAlternateInterfaceEPvh": unable to intercept function at 0x9951e78103f96b04; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass19deviceGetLocationIDEPvPj": unable to intercept function at 0x7921010103f91fbc; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass17interfaceReadPipeEPvhS0_Pj": unable to intercept function at 0x4347318103f96d54; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass18interfaceGetDeviceEPvPj": unable to intercept function at 0x976db30103f96adc; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass22interfaceGetPipeStatusEPvh": unable to intercept function at 0xd954c40103f96c90; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass29deviceCreateInterfaceIteratorEPvP25IOUSBFindInterfaceRequestPj": unable to intercept function at 0x9e1ac10103f921b0; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass37interfaceGetInterfaceAsyncEventSourceEPv": unable to intercept function at 0x802f668103f96858; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass22deviceGetDeviceAddressEPvPt": unable to intercept function at 0x7764720103f91f1c; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass32deviceGetManufacturerStringIndexEPvPh": unable to intercept function at 0x8a1b570103f922cc; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass26deviceDeviceRequestAsyncTOEPvP17IOUSBDevRequestTOPFvS0_iS0_ES0_": unable to intercept function at 0xd8652f0103f92234; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass18interfaceWritePipeEPvhS0_j": unable to intercept function at 0xc826ca0103f96d8c; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass26interfaceUSBInterfaceCloseEPv": unable to intercept function at 0xce2de68103f968fc; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass28deviceGetDeviceReleaseNumberEPvPt": unable to intercept function at 0xd65d2e8103f91ef4; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass27deviceCreateDeviceAsyncPortEPvPj": unable to intercept function at 0xac45728103f91d88; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass32interfaceLowLatencyDestroyBufferEPvS0_": unable to intercept function at 0x717be28103f9716c; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass25interfaceUSBInterfaceOpenEPv": unable to intercept function at 0x721dbf0103f968d0; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass23interfaceClearPipeStallEPvh": unable to intercept function at 0x2442558103f96d20; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass24interfaceGetDeviceVendorEPvPt": unable to intercept function at 0xaa19d38103f9699c; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass32interfaceGetInterfaceStringIndexEPvPh": unable to intercept function at 0xa96ef40103f96fbc; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass18interfaceResetPipeEPvh": unable to intercept function at 0xc2192c8103f96cf0; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass13interfaceStopEPv": unable to intercept function at 0x325c8b0103f96808; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass22deviceGetConfigurationEPvPh": unable to intercept function at 0x4438c00103f9200c; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass22deviceGetDeviceProductEPvPt": unable to intercept function at 0x2005478103f91ecc; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass32deviceGetSerialNumberStringIndexEPvPh": unable to intercept function at 0xeb5db28103f9232c; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass31deviceGetNumberOfConfigurationsEPvPh": unable to intercept function at 0xfd4eac0103f91f94; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass14interfaceStartEPvPK14__CFDictionaryj": unable to intercept function at 0x1b34478103f967e0; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass25interfaceWritePipeAsyncTOEPvhS0_jjjPFvS0_iS0_ES0_": unable to intercept function at 0x554d9e0103f96f8c; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass40interfaceCreateInterfaceAsyncEventSourceEPvPP17__CFRunLoopSource": unable to intercept function at 0x9e11778103f96830; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass11deviceProbeEPvPK14__CFDictionaryjPi": unable to intercept function at 0xa44628103f91cc0; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass24deviceGetIOUSBLibVersionEPvP10NumVersionS2_": unable to intercept function at 0x81d3a0103f923bc; please file a bug
Warning: Skipping "_ZN13IOUSBIUnknown13genericAddRefEPv": unable to intercept function at 0xbd39d60103f8f274; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass26interfaceGetPipePropertiesEPvhPhS1_S1_PtS1_": unable to intercept function at 0x4671b70103f96c60; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass31interfaceGetDeviceReleaseNumberEPvPt": unable to intercept function at 0xce14288103f969ec; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass33interfaceCreateInterfaceAsyncPortEPvPj": unable to intercept function at 0xbe314c0103f96880; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass31interfaceUnregisterNotificationEPvy": unable to intercept function at 0xab5f930103f97578; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass27interfaceReadIsochPipeAsyncEPvhS0_yjP14IOUSBIsocFramePFvS0_iS0_ES0_": unable to intercept function at 0xf945f00103f96e44; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass30interfaceGetEndpointPropertiesEPvhhhPhPtS1_": unable to intercept function at 0xc641068103f970a4; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass29deviceGetUSBDeviceInformationEPvPj": unable to intercept function at 0xc83a498103f92414; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass22deviceReturnExtraPowerEPvjj": unable to intercept function at 0xc445ab0103f92474; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass26interfaceGetInterfaceClassEPvPh": unable to intercept function at 0xce31500103f96924; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass24deviceSetConfigurationV2EPvhbb": unable to intercept function at 0xe10f78103f92510; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass25interfaceGetFrameListTimeEPvPj": unable to intercept function at 0x7126180103f971cc; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass30interfaceGetBandwidthAvailableEPvPj": unable to intercept function at 0xed23898103f9707c; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass22interfaceCreateStreamsEPvhj": unable to intercept function at 0xe363a30103f973e8; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass28interfaceGetPipePropertiesV3EPvhP23IOUSBEndpointProperties": unable to intercept function at 0xb2422e0103f97358; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass18interfaceAbortPipeEPvh": unable to intercept function at 0xfc09eb0103f96cc0; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass37interfaceFindNextAssociatedDescriptorEPvPKvh": unable to intercept function at 0xba3dae8103f97224; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass31interfaceClearPipeStallBothEndsEPvh": unable to intercept function at 0x3d1ab20103f97018; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass30interfaceGetInterfaceAsyncPortEPv": unable to intercept function at 0x7f01688103f968a8; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass32interfaceAcknowledgeNotificationEPvy": unable to intercept function at 0xe866320103f975a8; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass38interfaceLowLatencyWriteIsochPipeAsyncEPvhS0_yjjP24IOUSBLowLatencyIsocFramePFvS0_iS0_ES0_": unable to intercept function at 0xd23d8f8103f97104; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass28deviceUnregisterNotificationEPvy": unable to intercept function at 0xd622728103f92570; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass23deviceRequestExtraPowerEPvjjPj": unable to intercept function at 0xbc0acd8103f92444; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass29deviceRegisterForNotificationEPvyPFvS0_iS0_S0_ES0_Py": unable to intercept function at 0x1709e8103f92540; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass24interfaceSupportsStreamsEPvhPj": unable to intercept function at 0x8969e08103f973b8; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass27deviceGetProductStringIndexEPvPh": unable to intercept function at 0x8638c20103f922fc; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass31interfaceReadStreamsPipeAsyncTOEPvhjS0_jjjPFvS0_iS0_ES0_": unable to intercept function at 0x6762480103f974a8; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass21deviceGetDeviceVendorEPvPt": unable to intercept function at 0xe7178f0103f91ea4; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass26interfaceSetPipeIdlePolicyEPvhj": unable to intercept function at 0x4208a38103f97638; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass25interfaceGetDeviceProductEPvPt": unable to intercept function at 0x1c294a8103f969c4; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass29interfaceGetInterfaceSubClassEPvPh": unable to intercept function at 0x26022b0103f9694c; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass28interfaceGetAlternateSettingEPvPh": unable to intercept function at 0xad0e0d8103f96a64; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass30interfaceGetConfigurationValueEPvPh": unable to intercept function at 0xd61c3b0103f96a14; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass27interfaceGetIOUSBLibVersionEPvP10NumVersionS2_": unable to intercept function at 0x7902788103f971fc; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass29deviceAcknowledgeNotificationEPvy": unable to intercept function at 0xce16f38103f925a0; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass21deviceDeviceRequestTOEPvP17IOUSBDevRequestTO": unable to intercept function at 0x6556160103f9220c; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass30interfaceControlRequestAsyncTOEPvhP17IOUSBDevRequestTOPFvS0_iS0_ES0_": unable to intercept function at 0x6d5c590103f96ecc; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass27interfaceOverrideIdlePolicyEPvhbj": unable to intercept function at 0x48098d8103f972e4; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass17deviceResetDeviceEPv": unable to intercept function at 0x8315688103f92084; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass23deviceGetDeviceProtocolEPvPh": unable to intercept function at 0xad011a0103f91e7c; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass23interfaceRegisterDriverEPv": unable to intercept function at 0xfd0b900103f975d8; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass24deviceUSBDeviceOpenSeizeEPv": unable to intercept function at 0x9c2dba8103f921e0; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass29interfaceFindNextAltInterfaceEPvPKvP25IOUSBFindInterfaceRequest": unable to intercept function at 0x5931178103f97254; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass23deviceReEnumerateDeviceEPvj": unable to intercept function at 0xc0a298103f9235c; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass32interfaceWriteStreamsPipeAsyncTOEPvhjS0_jjjPFvS0_iS0_ES0_": unable to intercept function at 0xd3587b8103f974e0; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass19interfaceReadPipeTOEPvhS0_Pjjj": unable to intercept function at 0xd1127f8103f96efc; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass31interfaceGetBusMicroFrameNumberEPvPyP12UnsignedWide": unable to intercept function at 0x641c5b0103f9719c; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass30interfaceUSBInterfaceOpenSeizeEPv": unable to intercept function at 0x3722588103f96fec; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass28interfaceWriteIsochPipeAsyncEPvhS0_yjP14IOUSBIsocFramePFvS0_iS0_ES0_": unable to intercept function at 0x3b19f20103f96e74; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass20interfaceWritePipeTOEPvhS0_jjj": unable to intercept function at 0x1806928103f96f2c; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass28interfaceGetPipePropertiesV2EPvhPhS1_S1_PtS1_S1_S1_S2_": unable to intercept function at 0x6c15928103f97320; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass32deviceGetDeviceBusPowerAvailableEPvPj": unable to intercept function at 0x452bfb8103f91f44; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass36deviceGetBandwidthAvailableForDeviceEPvPj": unable to intercept function at 0x4a6b2b8103f924e0; please file a bug
Warning: Skipping "_ZN13IOUSBIUnknown21genericQueryInterfaceEPv11CFUUIDBytesPS0_": unable to intercept function at 0xc64ac0103f8f24c; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass11deviceStartEPvPK14__CFDictionaryj": unable to intercept function at 0x2f70340103f91ce8; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass26interfaceGetBusFrameNumberEPvPyP12UnsignedWide": unable to intercept function at 0x3257200103f96b2c; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass35deviceGetConfigurationDescriptorPtrEPvhPP28IOUSBConfigurationDescriptor": unable to intercept function at 0xbb2e698103f91fe4; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass28deviceGetBusMicroFrameNumberEPvPyP12UnsignedWide": unable to intercept function at 0xe72f5b8103f9238c; please file a bug
Warning: Skipping "_ZN16IOUSBDeviceClass23deviceGetBusFrameNumberEPvPyP12UnsignedWide": unable to intercept function at 0x723d8d0103f9205c; please file a bug
Warning: Skipping "_ZN19IOUSBInterfaceClass25interfaceControlRequestTOEPvhP17IOUSBDevRequestTO": unable to intercept function at 0x2c18fa8103f96ea4; please file a bug
```

`frida-trace -R accessoryd -i "*write*" -i "*EA*" -i "*iAP*" -i "*send*" -i "*[^h]read*" -i "*IOUSB*"`

Going to try just IOUSB now

```js
const m = Process.findModuleByName("IOUSBLib");
 
const syms = m.enumerateSymbols();

var addr;
 
for (let i = 0; i < syms.length; i++) {
    if (syms[i].name.indexOf("Read") !== -1 || syms[i].name.indexOf("Vendor") !== -1 || syms[i].name.indexOf("Product") !== -1 || syms[i].name.indexOf("Write") !== -1) {
 
        addr = syms[i].address;

        console.log("hooking", addr);
        console.log(DebugSymbol.fromAddress(addr));

        try {

        Interceptor.attach(addr, {
            onEnter(args) {
                console.log(DebugSymbol.fromAddress(addr));

                this.tid = Process.getCurrentThreadId();

                Stalker.follow(this.tid, {
                    events: {
                        call: true
                    },
                    onCallSummary(summary) {
                        for (let a in summary) {
                            const sym = DebugSymbol.fromAddress(ptr(a));

                            if (sym.moduleName) {
                                console.log(
                                    sym.moduleName,
                                    sym.name || "",
                                    summary[a]
                                );
                            }
                        }
                    }
                });
            },

            onLeave(retval) {
                Stalker.unfollow(this.tid);
                Stalker.garbageCollect();
            }
        });

        }
        catch (e) {
            console.log(e);
        }
    }
}
```

Seems very promising!
```js
hooking 0x104b507d4
0x104b507d4 IOUSBLib!IOUSBDeviceClass::GetDeviceVendor(unsigned short*)
hooking 0x104b507fc
0x104b507fc IOUSBLib!IOUSBDeviceClass::GetDeviceProduct(unsigned short*)
hooking 0x104b51ea4
0x104b51ea4 IOUSBLib!IOUSBDeviceClass::deviceGetDeviceVendor(void*, unsigned short*)
Error: unable to intercept function at 0x104b51ea4; please file a bug
hooking 0x104b51ecc
0x104b51ecc IOUSBLib!IOUSBDeviceClass::deviceGetDeviceProduct(void*, unsigned short*)
Error: unable to intercept function at 0x104b51ecc; please file a bug
hooking 0x104b522fc
0x104b522fc IOUSBLib!IOUSBDeviceClass::deviceGetProductStringIndex(void*, unsigned char*)
Error: unable to intercept function at 0x104b522fc; please file a bug
hooking 0x104b5093c
0x104b5093c IOUSBLib!IOUSBDeviceClass::USBDeviceGetProductStringIndex(unsigned char*)
hooking 0x104b54af0
0x104b54af0 IOUSBLib!IOUSBInterfaceClass::ReadPipeAsync(unsigned char, void*, unsigned int, unsigned int, unsigned int, void (*)(void*, int, void*), void*)
hooking 0x104b54ce0
0x104b54ce0 IOUSBLib!IOUSBInterfaceClass::WritePipeAsync(unsigned char, void*, unsigned int, unsigned int, unsigned int, void (*)(void*, int, void*), void*)
hooking 0x104b5391c
0x104b5391c IOUSBLib!IOUSBInterfaceClass::GetDeviceVendor(unsigned short*)
hooking 0x104b53944
0x104b53944 IOUSBLib!IOUSBInterfaceClass::GetDeviceProduct(unsigned short*)
hooking 0x104b556d0
0x104b556d0 IOUSBLib!IOUSBInterfaceClass::ReadStreamsPipeTO(unsigned char, unsigned int, void*, unsigned int*, unsigned int, unsigned int)
hooking 0x104b56d54
0x104b56d54 IOUSBLib!IOUSBInterfaceClass::interfaceReadPipe(void*, unsigned char, void*, unsigned int*)
Error: unable to intercept function at 0x104b56d54; please file a bug
hooking 0x104b55c28
0x104b55c28 IOUSBLib!IOUSBInterfaceClass::ReadIsochPipeAsync(unsigned char, void*, unsigned long long, unsigned int, IOUSBIsocFrame*, void (*)(void*, int, void*), void*)
hooking 0x104b557cc
0x104b557cc IOUSBLib!IOUSBInterfaceClass::WriteStreamsPipeTO(unsigned char, unsigned int, void*, unsigned int, unsigned int, unsigned int)
hooking 0x104b56d8c
0x104b56d8c IOUSBLib!IOUSBInterfaceClass::interfaceWritePipe(void*, unsigned char, void*, unsigned int)
Error: unable to intercept function at 0x104b56d8c; please file a bug
hooking 0x104b55d58
0x104b55d58 IOUSBLib!IOUSBInterfaceClass::WriteIsochPipeAsync(unsigned char, void*, unsigned long long, unsigned int, IOUSBIsocFrame*, void (*)(void*, int, void*), void*)
hooking 0x104b56efc
0x104b56efc IOUSBLib!IOUSBInterfaceClass::interfaceReadPipeTO(void*, unsigned char, void*, unsigned int*, unsigned int, unsigned int)
Error: unable to intercept function at 0x104b56efc; please file a bug
hooking 0x104b56f2c
0x104b56f2c IOUSBLib!IOUSBInterfaceClass::interfaceWritePipeTO(void*, unsigned char, void*, unsigned int, unsigned int, unsigned int)
Error: unable to intercept function at 0x104b56f2c; please file a bug
hooking 0x104b558a8
0x104b558a8 IOUSBLib!IOUSBInterfaceClass::ReadStreamsPipeAsyncTO(unsigned char, unsigned int, void*, unsigned int, unsigned int, unsigned int, void (*)(void*, int, void*), void*)
hooking 0x104b56dc4
0x104b56dc4 IOUSBLib!IOUSBInterfaceClass::interfaceReadPipeAsync(void*, unsigned char, void*, unsigned int, void (*)(void*, int, void*), void*)
hooking 0x104b559b0
0x104b559b0 IOUSBLib!IOUSBInterfaceClass::WriteStreamsPipeAsyncTO(unsigned char, unsigned int, void*, unsigned int, unsigned int, unsigned int, void (*)(void*, int, void*), void*)
hooking 0x104b56e04
0x104b56e04 IOUSBLib!IOUSBInterfaceClass::interfaceWritePipeAsync(void*, unsigned char, void*, unsigned int, void (*)(void*, int, void*), void*)
hooking 0x104b5699c
0x104b5699c IOUSBLib!IOUSBInterfaceClass::interfaceGetDeviceVendor(void*, unsigned short*)
Error: unable to intercept function at 0x104b5699c; please file a bug
hooking 0x104b56f5c
0x104b56f5c IOUSBLib!IOUSBInterfaceClass::interfaceReadPipeAsyncTO(void*, unsigned char, void*, unsigned int, unsigned int, unsigned int, void (*)(void*, int, void*), void*)
Error: unable to intercept function at 0x104b56f5c; please file a bug
hooking 0x104b569c4
0x104b569c4 IOUSBLib!IOUSBInterfaceClass::interfaceGetDeviceProduct(void*, unsigned short*)
Error: unable to intercept function at 0x104b569c4; please file a bug
hooking 0x104b56f8c
0x104b56f8c IOUSBLib!IOUSBInterfaceClass::interfaceWritePipeAsyncTO(void*, unsigned char, void*, unsigned int, unsigned int, unsigned int, void (*)(void*, int, void*), void*)
Error: unable to intercept function at 0x104b56f8c; please file a bug
hooking 0x104b57448
0x104b57448 IOUSBLib!IOUSBInterfaceClass::interfaceReadStreamsPipeTO(void*, unsigned char, unsigned int, void*, unsigned int*, unsigned int, unsigned int)
Error: unable to intercept function at 0x104b57448; please file a bug
hooking 0x104b56e44
0x104b56e44 IOUSBLib!IOUSBInterfaceClass::interfaceReadIsochPipeAsync(void*, unsigned char, void*, unsigned long long, unsigned int, IOUSBIsocFrame*, void (*)(void*, int, void*), void*)
Error: unable to intercept function at 0x104b56e44; please file a bug
hooking 0x104b57478
0x104b57478 IOUSBLib!IOUSBInterfaceClass::interfaceWriteStreamsPipeTO(void*, unsigned char, unsigned int, void*, unsigned int, unsigned int, unsigned int)
Error: unable to intercept function at 0x104b57478; please file a bug
hooking 0x104b55e8c
0x104b55e8c IOUSBLib!IOUSBInterfaceClass::LowLatencyReadIsochPipeAsync(unsigned char, void*, unsigned long long, unsigned int, unsigned int, IOUSBLowLatencyIsocFrame*, void (*)(void*, int, void*), void*)
hooking 0x104b56e74
0x104b56e74 IOUSBLib!IOUSBInterfaceClass::interfaceWriteIsochPipeAsync(void*, unsigned char, void*, unsigned long long, unsigned int, IOUSBIsocFrame*, void (*)(void*, int, void*), void*)
Error: unable to intercept function at 0x104b56e74; please file a bug
hooking 0x104b55fc0
0x104b55fc0 IOUSBLib!IOUSBInterfaceClass::LowLatencyWriteIsochPipeAsync(unsigned char, void*, unsigned long long, unsigned int, unsigned int, IOUSBLowLatencyIsocFrame*, void (*)(void*, int, void*), void*)
hooking 0x104b574a8
0x104b574a8 IOUSBLib!IOUSBInterfaceClass::interfaceReadStreamsPipeAsyncTO(void*, unsigned char, unsigned int, void*, unsigned int, unsigned int, unsigned int, void (*)(void*, int, void*), void*)
Error: unable to intercept function at 0x104b574a8; please file a bug
hooking 0x104b574e0
0x104b574e0 IOUSBLib!IOUSBInterfaceClass::interfaceWriteStreamsPipeAsyncTO(void*, unsigned char, unsigned int, void*, unsigned int, unsigned int, unsigned int, void (*)(void*, int, void*), void*)
Error: unable to intercept function at 0x104b574e0; please file a bug
hooking 0x104b570cc
0x104b570cc IOUSBLib!IOUSBInterfaceClass::interfaceLowLatencyReadIsochPipeAsync(void*, unsigned char, void*, unsigned long long, unsigned int, unsigned int, IOUSBLowLatencyIsocFrame*, void (*)(void*, int, void*), void*)
Error: unable to intercept function at 0x104b570cc; please file a bug
hooking 0x104b57104
0x104b57104 IOUSBLib!IOUSBInterfaceClass::interfaceLowLatencyWriteIsochPipeAsync(void*, unsigned char, void*, unsigned long long, unsigned int, unsigned int, IOUSBLowLatencyIsocFrame*, void (*)(void*, int, void*), void*)
Error: unable to intercept function at 0x104b57104; please file a bug
hooking 0x104b549f4
0x104b549f4 IOUSBLib!IOUSBInterfaceClass::ReadPipe(unsigned char, void*, unsigned int*, unsigned int, unsigned int)
hooking 0x104b54c00
0x104b54c00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
[Remote::accessoryd ]-> 0x104b54c00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
0x104b54c00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
0x104b54c00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
0x104b54c00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
libsystem_trace.dylib DYLD-STUB$$voucher_activity_trace_v 1
libsystem_trace.dylib DYLD-STUB$$memcpy 1
IOKit DYLD-STUB$$memcpy 4
libsystem_trace.dylib _os_log 1
USBHost 0xa8f8 (0x1f4e2b8f8) 1
libsystem_pthread.dylib ___chkstk_darwin 3
libsystem_kernel.dylib mach_msg2_trap 1
libsystem_trace.dylib DYLD-STUB$$voucher_get_activity_id 8
libsystem_trace.dylib _os_log_impl_flatten_and_send 1
libdispatch.dylib DYLD-STUB$$memcpy 2
IOUSBLib IOUSBInterfaceClass::interfaceReadPipeAsync(void*, unsigned char, void*, unsigned int, void (*)(void*, int, void*), void*) 1
IOKit io_connect_async_method 2
libsystem_blocks.dylib _Block_copy 1
IOUSBLib DYLD-STUB$$IOConnectCallAsyncMethod 2
IOUSBLib DYLD-STUB$$IONotificationPortGetMachPort 2
IOKit DYLD-STUB$$memcpy 2
libsystem_kernel.dylib mach_msg2_trap 1
libsystem_pthread.dylib ___chkstk_darwin 1
libsystem_trace.dylib DYLD-STUB$$voucher_get_activity_id 5
USBHost 0xa8f8 (0x1f4e2b8f8) 1
libsystem_blocks.dylib _Block_copy 1
libsystem_trace.dylib _os_log 1
libsystem_trace.dylib _os_log_impl_flatten_and_send 1
IOKit DYLD-STUB$$memcpy 2
0x104b54c00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
0x104b54c00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
IOUSBLib IOUSBInterfaceClass::interfaceReadPipeAsync(void*, unsigned char, void*, unsigned int, void (*)(void*, int, void*), void*) 1
libsystem_trace.dylib DYLD-STUB$$voucher_activity_trace_v 1
libsystem_trace.dylib DYLD-STUB$$voucher_get_activity_id 3
libsystem_trace.dylib DYLD-STUB$$memcpy 1
libdispatch.dylib DYLD-STUB$$memcpy 2
IOUSBLib DYLD-STUB$$IONotificationPortGetMachPort 1
IOKit io_connect_async_method 1
IOUSBLib DYLD-STUB$$IOConnectCallAsyncMethod 1
libsystem_pthread.dylib ___chkstk_darwin 1
IOKit DYLD-STUB$$memcpy 2
libsystem_kernel.dylib mach_msg2_trap 1
IOKit DYLD-STUB$$memcpy 1
IOKit DYLD-STUB$$memcpy 1
USBHost 0xa8f8 (0x1f4e2b8f8) 1
libsystem_trace.dylib DYLD-STUB$$voucher_get_activity_id 2
libsystem_trace.dylib _os_log 1
libsystem_trace.dylib DYLD-STUB$$voucher_activity_trace_v 1
libsystem_blocks.dylib _Block_copy 1
libsystem_trace.dylib _os_log_impl_flatten_and_send 1
libsystem_pthread.dylib ___chkstk_darwin 1
libsystem_trace.dylib DYLD-STUB$$voucher_get_activity_id 4
libsystem_trace.dylib DYLD-STUB$$memcpy 1
0x104b54c00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
0x104b54c00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
IOUSBLib IOUSBInterfaceClass::interfaceReadPipeAsync(void*, unsigned char, void*, unsigned int, void (*)(void*, int, void*), void*) 1
libdispatch.dylib DYLD-STUB$$memcpy 2
libsystem_trace.dylib DYLD-STUB$$voucher_get_activity_id 2
IOUSBLib DYLD-STUB$$IONotificationPortGetMachPort 1
IOUSBLib DYLD-STUB$$IOConnectCallAsyncMethod 1
IOKit io_connect_async_method 1
libsystem_pthread.dylib ___chkstk_darwin 1
IOKit DYLD-STUB$$memcpy 1
IOKit DYLD-STUB$$memcpy 1
libsystem_kernel.dylib mach_msg2_trap 1
IOKit DYLD-STUB$$memcpy 1
IOKit DYLD-STUB$$memcpy 1
USBHost 0xa8f8 (0x1f4e2b8f8) 1
libsystem_trace.dylib DYLD-STUB$$voucher_get_activity_id 2
libsystem_trace.dylib DYLD-STUB$$voucher_get_activity_id 2
libsystem_blocks.dylib _Block_copy 1
libsystem_trace.dylib _os_log 1
libsystem_trace.dylib DYLD-STUB$$voucher_get_activity_id 1
libsystem_pthread.dylib ___chkstk_darwin 1
libsystem_trace.dylib _os_log_impl_flatten_and_send 1
libsystem_trace.dylib DYLD-STUB$$memcpy 1
libsystem_trace.dylib DYLD-STUB$$voucher_get_activity_id 1
libsystem_trace.dylib DYLD-STUB$$voucher_activity_trace_v 1
libdispatch.dylib DYLD-STUB$$memcpy 2
libsystem_trace.dylib DYLD-STUB$$voucher_get_activity_id 2
IOUSBLib IOUSBInterfaceClass::interfaceReadPipeAsync(void*, unsigned char, void*, unsigned int, void (*)(void*, int, void*), void*) 1
0x104b54c00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
0x104b54c00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
IOUSBLib DYLD-STUB$$IONotificationPortGetMachPort 1
```


Let's inspect WritePipe specifically:
```js
const m = Process.findModuleByName("IOUSBLib");
 
const syms = m.enumerateSymbols();

var addr;
 
for (let i = 0; i < syms.length; i++) {
    if (syms[i].name.indexOf("WritePipe") !== -1) {
 
        addr = syms[i].address;

        console.log("hooking", addr);
        console.log(DebugSymbol.fromAddress(addr));

        try {

        Interceptor.attach(addr, {
            onEnter(args) {
                console.log("Hi from");
                console.log(DebugSymbol.fromAddress(addr));

                const p = ptr(args[2]);
 
                console.log(hexdump(p, {
                    length: 64,
                    ansi: true
                }));
            },

            onLeave(retval) {
            }
        });

        }
        catch (e) {
            console.log(e);
        }
    }
}
```

```
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
100ec0068  ff 55 02 00 ee 10 00 00 06 00 00 00 a0 03 02 01  .U..............
100ec0078  02 30 0a 06 08 2a 86 48 ce 3d 04 03 02 30 59 30  .0...*.H.=...0Y0
100ec0088  13 06 07 2a 86 48 ce 3d 02 01 06 08 2a 86 48 ce  ...*.H.=....*.H.
100ec0098  3d 03 01 07 03 42 00 30 75 31 2d 30 2b 06 03 55  =....B.0u1-0+..U
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8cb3d280  ff 5a 00 17 c0 25 00 00 ab 01 7f ff ff 0b b8 05  .Z...%..........
e8cb3d290  dc 01 00 0a 00 01 d2 00 00 00 00 00 00 00 00 00  ................
e8cb3d2a0  d0 fc 02 2c 02 00 00 00 58 e1 4d ce 01 00 00 00  ...,....X.M.....
e8cb3d2b0  e0 fb d4 2a 02 00 00 00 38 e0 4d ce 01 00 00 00  ...*....8.M.....
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8cc423d0  ff 5a 00 10 40 26 00 0a 27 40 40 00 06 aa 00 d0  .Z..@&..'@@.....
e8cc423e0  2f 75 73 72 2f 6c 69 62 00 00 00 00 00 00 00 00  /usr/lib........
e8cc423f0  00 00 08 80 02 00 00 00 91 0a cd 8c 0e 10 11 00  ................
e8cc42400  00 00 00 00 00 00 00 00 c0 2d 99 29 02 00 00 00  .........-.)....
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8c01fc00  ff 5a 00 09 40 26 01 00 37 00 00 00 00 00 00 00  .Z..@&..7.......
e8c01fc10  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e8c01fc20  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e8c01fc30  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8cc53580  ff 5a 00 34 40 27 01 0a 01 40 40 00 2a aa 02 00  .Z.4@'...@@.*...
e8cc53590  24 00 00 97 dd 5c 79 d9 da 30 5c 0a 77 37 e5 fa  $....\y..0\.w7..
e8cc535a0  4d 37 f7 92 d5 2d 15 f0 5a fa 4d aa c7 89 68 2c  M7...-..Z.M...h,
e8cc535b0  7d 01 a5 01 00 00 00 00 00 00 00 00 00 00 00 00  }...............
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8e011000  ff 5a 00 09 40 27 02 00 35 00 00 00 00 00 00 00  .Z..@'..5.......
e8e011010  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e8e011020  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e8e011030  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8c815a90  ff 5a 00 10 40 28 02 0a 23 40 40 00 06 aa 05 cb  .Z..@(..#@@.....
e8c815aa0  31 12 97 29 02 a5 0e 03 00 00 20 03 2f 00 53 00  1..)...... ./.S.
e8c815ab0  79 00 73 00 74 00 65 00 6d 00 2f 00 4c 00 69 00  y.s.t.e.m./.L.i.
e8c815ac0  62 00 72 00 61 00 72 00 79 00 2f 00 50 00 72 00  b.r.a.r.y./.P.r.
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8cb093b0  ff 5a 00 10 40 29 02 0a 22 40 40 00 06 1d 00 5d  .Z..@).."@@....]
e8cb093c0  01 00 08 a0 02 00 00 00 e0 b1 cb 2b 02 88 05 00  ...........+....
e8cb093d0  00 00 00 00 00 00 00 00 e0 8d 96 29 02 00 00 00  ...........)....
e8cb093e0  00 00 08 80 02 00 00 00 28 b2 cb 2b 02 5b 04 00  ........(..+.[..
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8c01fc00  ff 5a 00 09 40 29 03 00 32 00 00 00 00 00 00 00  .Z..@)..2.......
e8c01fc10  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e8c01fc20  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e8c01fc30  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8ca63500  ff 5a 00 10 40 2a 03 0a 20 40 40 00 06 1d 02 5b  .Z..@*.. @@....[
e8ca63510  00 ac 01 8d 0e 00 00 00 d9 00 00 00 18 00 00 00  ................
e8ca63520  14 58 29 db 81 b4 79 bf b8 ba 22 db 01 f9 56 6e  .X)...y..."...Vn
e8ca63530  98 8f 29 db 81 78 39 cd a0 50 4b 2a 02 00 00 00  ..)..x9..PK*....
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8e011000  ff 5a 00 09 40 2a 04 00 30 00 00 00 00 00 00 00  .Z..@*..0.......
e8e011010  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e8e011020  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e8e011030  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8d029c00  ff 5a 00 09 40 2a 05 00 2f 00 00 00 00 00 00 00  .Z..@*../.......
e8d029c10  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e8d029c20  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e8d029c30  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8cb0e1a0  ff 5a 00 15 40 2b 05 0a 18 40 40 00 0b ae 01 00  .Z..@+...@@.....
e8cb0e1b0  05 00 02 02 bd 00 00 00 00 00 00 00 00 00 00 00  ................
e8cb0e1c0  49 a3 96 29 02 c2 67 01 8c 07 00 00 01 00 00 00  I..)..g.........
e8cb0e1d0  24 39 32 32 38 36 30 35 32 2d 30 43 37 38 2d 34  $92286052-0C78-4
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8cfe0000  bb aa 05 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e8cfe0010  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e8cfe0020  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e8cfe0030  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8f820000  bb aa 06 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e8f820010  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e8f820020  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
e8f820030  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
```

OH HECK YEAH THIS IS OPEN SOURCE
https://github.com/opensource-apple/IOUSBFamily/blob/master/IOUSBLib/Classes/IOUSBInterfaceClass.cpp#L1393

```js
const m = Process.findModuleByName("IOUSBLib");
 
const syms = m.enumerateSymbols();

var addr;
 
for (let i = 0; i < syms.length; i++) {
    if (syms[i].name.indexOf("WritePipe") !== -1) {
 
        addr = syms[i].address;

        console.log("hooking", addr);
        console.log(DebugSymbol.fromAddress(addr));

        try {

        Interceptor.attach(addr, {
            onEnter(args) {
                console.log("Hi from");
                console.log(DebugSymbol.fromAddress(addr));

                const p = ptr(args[2]);

                const len = ptr(args[3]).toUInt32();
 
                console.log(hexdump(p, {
                    length: len,
                    ansi: true
                }));
            },

            onLeave(retval) {
            }
        });

        }
        catch (e) {
            console.log(e);
        }
    }
}
```

Booyah!
```js
[Remote::accessoryd ]-> Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
100ec0068  ff 55 02 00 ee 10                                .U....
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8ca62410  ff 5a 00 17 c0 b0 00 00 20 01 7f ff ff 0b b8 05  .Z...... .......
e8ca62420  dc 01 00 0a 00 01 d2                             .......
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8cb0ade0  ff 5a 00 10 40 b1 00 0a 9c 40 40 00 06 aa 00 d0  .Z..@....@@.....
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8d02a000  ff 5a 00 09 40 b1 01 00 ac                       .Z..@....
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8c853ed0  ff 5a 00 34 40 b2 01 0a 76 40 40 00 2a aa 02 00  .Z.4@...v@@.*...
e8c853ee0  24 00 00 57 54 a7 82 e7 57 e6 e6 18 41 27 92 0c  $..WT...W...A'..
e8c853ef0  86 19 f5 73 e0 bb ea 9e d2 64 1a c4 17 fc d5 b8  ...s.....d......
e8c853f00  07 65 9b a5                                      .e..
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8d02a000  ff 5a 00 09 40 b2 02 00 aa                       .Z..@....
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8ca673c0  ff 5a 00 10 40 b3 02 0a 98 40 40 00 06 aa 05 cb  .Z..@....@@.....
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8ca45000  ff 5a 00 10 40 b4 02 0a 97 40 40 00 06 1d 00 5d  .Z..@....@@....]
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8d817e00  ff 5a 00 09 40 b4 03 00 a7                       .Z..@....
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8cb17000  ff 5a 00 10 40 b5 03 0a 95 40 40 00 06 1d 02 5b  .Z..@....@@....[
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8d813c00  ff 5a 00 09 40 b5 04 00 a5                       .Z..@....
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8d02a000  ff 5a 00 09 40 b5 05 00 a4                       .Z..@....
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8cb422e0  ff 5a 00 15 40 b6 05 0a 8d 40 40 00 0b ae 01 00  .Z..@....@@.....
e8cb422f0  05 00 02 02 bd                                   .....
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8cfe0000  bb aa 05 00 00                                   .....
Hi from
0x10105cc00 IOUSBLib!IOUSBInterfaceClass::WritePipe(unsigned char, void*, unsigned int, unsigned int, unsigned int)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8f820000  bb aa 06 00 00                                   .....
```

Is this sequence always the same? No, but the structure is the same (see 1.txt, 2.txt)
Can we capture reads also? (oops yes we can but forgot that full JPEG info is there sometimes...clearing terminal)

```js
const m = Process.findModuleByName("IOUSBLib");
 
const syms = m.enumerateSymbols();
 
for (let i = 0; i < syms.length; i++) {
    if (syms[i].name.indexOf("ReadPipe") !== -1 || syms[i].name.indexOf("WritePipe") !== -1) {
 
        var addr = syms[i].address;

        console.log("hooking", addr);
        console.log(DebugSymbol.fromAddress(addr));

        try {

        Interceptor.attach(addr, {
            onEnter(args) {
                console.log(DebugSymbol.fromAddress(syms[i].address));

                const p = ptr(args[2]);

                const len = ptr(args[3]).toUInt32();
 
                console.log(hexdump(p, {
                    length: Math.min(len, 128),
                    ansi: true
                }));
            },

            onLeave(retval) {
            }
        });

        }
        catch (e) {
            console.log(e);
        }
    }
}
```

I think we have got it, or at least the framework to capture traffic (!!!!!!!!)

I've truncated to 128 bytes here because otherwise the depstech app freezes because of network delay I assume, but we have a preview:

See usb_traffic_128.txt

Let's clean it up a bit (avoiding duplication etc):
```js
const m = Process.findModuleByName("IOUSBLib");
 
const syms = m.enumerateSymbols();
 
for (let i = 0; i < syms.length; i++) {
    if ((syms[i].name.indexOf("WritePipe") !== -1) && syms[i].name.indexOf("interface") === -1) {
 
        var addr = syms[i].address;

        console.log("hooking", addr);
        console.log(DebugSymbol.fromAddress(addr));

        try {

        Interceptor.attach(addr, {
            onEnter(args) {
                console.log(DebugSymbol.fromAddress(syms[i].address));

                const p = ptr(args[2]);

                const len = ptr(args[3]).toUInt32();
 
                console.log(hexdump(p, {
                    length: Math.min(len, 1024),
                    ansi: true
                }));
            },

            onLeave(retval) {
            }
        });

        }
        catch (e) {
            console.log(e);
        }
    }
}
```

usb_traffic_1024.txt

This is probably naive but I'm going to try to write a PyUSB program that just sends the exact same write packets that my phone sent, maybe it'll work?

stream.py

`ssh -L 27042:localhost:27042 mobile@PHONE_IP_ADDRESS` to forward frida port

Note: command to switch cameras is
```
0x10105cce0 IOUSBLib!IOUSBInterfaceClass::WritePipeAsync(unsigned char, void*, unsigned int, unsigned int, unsigned int, void (*)(void*, int, void*), void*)
            0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F  0123456789ABCDEF
e8f860000  bb aa 0b 03 00 01 08 00                          ........
```