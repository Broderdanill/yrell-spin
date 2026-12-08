import {NgModule} from '@angular/core';
import {RX_STANDARD_PROPS_DESC,RxViewComponentRegistryService,ViewComponentPropertyType} from '@helix/platform/view/api';
import {YrellSpinComponent} from './runtime/yrell-spin.component';
import {YrellSpinDesignComponent} from './design/yrell-spin-design.component';
import {YrellSpinDesignModel} from './design/yrell-spin-design.model';
import {inputs,outputs} from './yrell-spin.types';
@NgModule()
export class YrellSpinRegistrationModule {constructor(registry:RxViewComponentRegistryService){registry.register({type:'com-yrell-spin-wheel',name:'Yrell Spin Wheel',group:'Yrell Spin',icon:'wall',component:YrellSpinComponent,designComponent:YrellSpinDesignComponent,designComponentModel:YrellSpinDesignModel,properties:[...inputs.map(name=>({name,type:ViewComponentPropertyType.String,enableExpressionEvaluation:['qualificationInput','preselectedInput'].includes(name)})),...outputs.map(name=>({name,type:ViewComponentPropertyType.String,enableExpressionEvaluation:false})),...RX_STANDARD_PROPS_DESC]});}}
