import {Injector} from '@angular/core';
import {IViewDesignerComponentModel,RX_STANDARD_PROPS_DEFAULT_VALUES} from '@helix/platform/view/api';
import {IViewComponentDesignSandbox,ViewDesignerComponentModel} from '@helix/platform/view/designer';
import {TextFormControlComponent,ExpressionFormControlComponent} from '@helix/platform/shared/components';
import {takeUntil} from 'rxjs/operators';
import {IYrellSpinProperties,groups,defaults,outputs} from '../yrell-spin.types';
export class YrellSpinDesignModel extends ViewDesignerComponentModel implements IViewDesignerComponentModel<IYrellSpinProperties>{
 constructor(protected injector:Injector,protected sandbox:IViewComponentDesignSandbox){
  super(injector,sandbox);
  const dynamic=new Set(['qualificationInput','preselectedInput']);
  sandbox.updateInspectorConfig({inspectorSectionConfigs:Object.entries(groups).map(([label,fields])=>({label,controls:fields.map(name=>dynamic.has(name)?{name,component:ExpressionFormControlComponent,options:{label:name,dataDictionary$:this.expressionConfigurator.getDataDictionary(),operators:this.expressionConfigurator.getOperators()}}:{name,component:TextFormControlComponent,options:{label:name}})}))});
  sandbox.getComponentPropertyValue('name').pipe(takeUntil(sandbox.destroyed$)).subscribe(name=>sandbox.setCommonDataDictionary({label:'Yrell Spin'+(name?' ('+String(name)+')':''),children:outputs.map(k=>({label:k,expression:this.getExpressionForProperty(k)}))}));
 }
 static getInitialProperties(input?:IYrellSpinProperties){return {...RX_STANDARD_PROPS_DEFAULT_VALUES,...defaults,...input};}
}
